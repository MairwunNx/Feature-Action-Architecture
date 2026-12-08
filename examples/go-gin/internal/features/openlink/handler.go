package openlink

import (
	"net/http"

	"github.com/gin-gonic/gin"
)

type Handler struct{ openLink openLink }

func newHandler(openLink openLink) *Handler { return &Handler{openLink} }

func (h *Handler) Handle(c *gin.Context) {
	target, err := h.openLink(c.Request.Context(), c.Param("code"))
	if err != nil {
		c.Error(err)
		return
	}
	c.Redirect(http.StatusFound, target)
}
