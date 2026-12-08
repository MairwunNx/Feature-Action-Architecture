package app

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"

	"faa-example/links/internal/shared/infra"

	"github.com/gin-gonic/gin"
	"go.uber.org/fx"
	"go.uber.org/fx/fxtest"
)

func newTestRouter(t *testing.T) *gin.Engine {
	gin.SetMode(gin.TestMode)
	var router *gin.Engine
	app := fxtest.New(t, fx.Supply(infra.Config{BaseURL: "https://s.example", DBPath: ":memory:"}), Module, fx.Populate(&router))
	app.RequireStart()
	t.Cleanup(app.RequireStop)
	return router
}

func call(router *gin.Engine, method, path, body string) *httptest.ResponseRecorder {
	rec := httptest.NewRecorder()
	router.ServeHTTP(rec, httptest.NewRequest(method, path, strings.NewReader(body)))
	return rec
}

func TestShortLinkRedirectsAndShowsUpInTop(t *testing.T) {
	router := newTestRouter(t)

	created := call(router, "POST", "/links", `{"url": "https://example.com/"}`)
	if created.Code != http.StatusCreated {
		t.Fatalf("create: got %d %s", created.Code, created.Body)
	}
	var link struct{ Code string }
	json.Unmarshal(created.Body.Bytes(), &link)

	opened := call(router, "GET", "/"+link.Code, "")
	if opened.Code != http.StatusFound || opened.Header().Get("Location") != "https://example.com/" {
		t.Fatalf("open: got %d %q", opened.Code, opened.Header().Get("Location"))
	}

	top := call(router, "GET", "/links/top", "")
	want := `[{"code":"` + link.Code + `","url":"https://example.com/","clicks":1}]`
	if top.Code != http.StatusOK || top.Body.String() != want {
		t.Fatalf("top: got %d %s, want %s", top.Code, top.Body, want)
	}
}

func TestUnknownCodeAnswers404(t *testing.T) {
	if rec := call(newTestRouter(t), "GET", "/nope", ""); rec.Code != http.StatusNotFound {
		t.Fatalf("got %d", rec.Code)
	}
}

func TestLimitThatIsNotAnIntegerAnswers400(t *testing.T) {
	rec := call(newTestRouter(t), "GET", "/links/top?limit=abc", "")
	if rec.Code != http.StatusBadRequest || !strings.Contains(rec.Body.String(), `"error"`) {
		t.Fatalf("got %d %s", rec.Code, rec.Body)
	}
}

func TestBodyThatIsNotJSONAnswers400(t *testing.T) {
	rec := call(newTestRouter(t), "POST", "/links", "not json")
	if rec.Code != http.StatusBadRequest || !strings.Contains(rec.Body.String(), `"error"`) {
		t.Fatalf("got %d %s", rec.Code, rec.Body)
	}
}
