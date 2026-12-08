package toplinks

import (
	"net/http"
	"strconv"

	"faa-example/links/internal/shared/lib"

	"github.com/gin-gonic/gin"
)

type Handler struct{ topLinks topLinks }

func newHandler(topLinks topLinks) *Handler { return &Handler{topLinks} }

func (h *Handler) Handle(c *gin.Context) {
	limit, err := strconv.Atoi(c.DefaultQuery("limit", "10"))
	if err != nil {
		c.Error(lib.InvalidInputError{Message: "The limit must be a number"})
		return
	}
	links, err := h.topLinks(c.Request.Context(), limit)
	if err != nil {
		c.Error(err)
		return
	}
	c.JSON(http.StatusOK, links)
}
