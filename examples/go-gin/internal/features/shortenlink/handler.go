package shortenlink

import (
	"net/http"

	"faa-example/links/internal/shared/lib"

	"github.com/gin-gonic/gin"
)

type Handler struct{ shortenLink shortenLink }

func newHandler(shortenLink shortenLink) *Handler { return &Handler{shortenLink} }

func (h *Handler) Handle(c *gin.Context) {
	var body struct {
		URL string `json:"url"`
	}
	if err := c.ShouldBindJSON(&body); err != nil {
		c.Error(lib.InvalidInputError{Message: "The body must be JSON with a url"})
		return
	}
	res, err := h.shortenLink(c.Request.Context(), body.URL)
	if err != nil {
		c.Error(err)
		return
	}
	c.JSON(http.StatusCreated, res)
}
