export const inTitlePagesMode = () =>
  import.meta.env.VITE_TITLE_PAGES_MODE === "true";

export const getRedirectUrl = (): string | undefined =>
  import.meta.env.VITE_REDIRECT_URL || undefined;
