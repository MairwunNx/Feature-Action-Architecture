package infra

import "os"

type Config struct {
	Port    string
	BaseURL string
	DBPath  string
}

func LoadConfig() Config {
	return Config{
		Port:    env("PORT", "3000"),
		BaseURL: env("BASE_URL", "http://localhost:3000"),
		DBPath:  env("DB_PATH", "links.sqlite"),
	}
}

func env(key, fallback string) string {
	if v, ok := os.LookupEnv(key); ok {
		return v
	}
	return fallback
}
