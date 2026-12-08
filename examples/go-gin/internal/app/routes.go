package app

import (
	"errors"
	"net/http"

	"faa-example/links/internal/features/openlink"
	"faa-example/links/internal/features/shortenlink"
	"faa-example/links/internal/features/toplinks"
	"faa-example/links/internal/shared/lib"

	"github.com/gin-gonic/gin"
)

func newRouter(shorten *shortenlink.Handler, open *openlink.Handler, top *toplinks.Handler) *gin.Engine {
	r := gin.New()
	r.Use(gin.Recovery(), mapErrors)
	r.POST("/links", shorten.Handle)
	r.GET("/links/top", top.Handle)
	r.GET("/:code", open.Handle)
	return r
}

// mapErrors turns the two shared errors into HTTP codes, in one place for every feature.
func mapErrors(c *gin.Context) {
	c.Next()
	last := c.Errors.Last()
	if last == nil {
		return
	}
	var invalid lib.InvalidInputError
	var notFound lib.NotFoundError
	switch {
	case errors.As(last.Err, &invalid):
		c.JSON(http.StatusBadRequest, gin.H{"error": invalid.Error()})
	case errors.As(last.Err, &notFound):
		c.JSON(http.StatusNotFound, gin.H{"error": notFound.Error()})
	default:
		c.JSON(http.StatusInternalServerError, gin.H{"error": "internal error"})
	}
}
