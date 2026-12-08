package com.example.shared.lib;

/** The thing the client asked for doesn’t exist. The app answers 404. */
public class NotFound extends RuntimeException {

    public NotFound(String message) {
        super(message);
    }
}
