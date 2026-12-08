package com.example.shared.lib;

/** The input breaks a business rule. The app answers 400. */
public class InvalidInput extends RuntimeException {

    public InvalidInput(String message) {
        super(message);
    }
}
