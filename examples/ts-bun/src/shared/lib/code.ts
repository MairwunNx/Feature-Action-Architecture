const ALPHABET = "abcdefghijkmnpqrstuvwxyz23456789";

/** A random short code, such as "k3x9q2". */
export const newCode = (length = 6): string =>
  Array.from(crypto.getRandomValues(new Uint8Array(length)), (byte) => ALPHABET[byte % ALPHABET.length]).join("");

export type NewCode = () => string;
