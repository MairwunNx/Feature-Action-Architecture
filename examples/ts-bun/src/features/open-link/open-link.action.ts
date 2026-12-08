import type { LinkDal } from "#entities/link/index.ts";
import { NotFound } from "#shared/lib/errors.ts";

/** Finds where a short code leads and counts the click. */
export const createOpenLinkAction = (linkDal: LinkDal) => async (code: string) => {
  const link = linkDal.findByCode(code);
  if (!link) throw new NotFound(`No link ${code}`);
  linkDal.addClick(code);
  return link.url;
};
createOpenLinkAction.inject = ["linkDal"] as const;

export type OpenLink = ReturnType<typeof createOpenLinkAction>;
