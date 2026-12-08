/** The input breaks a business rule. The app answers 400. */
export class InvalidInput extends Error {}

/** The thing the client asked for doesn't exist. The app answers 404. */
export class NotFound extends Error {}
