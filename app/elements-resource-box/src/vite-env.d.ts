/// <reference types="vite/client" />
/// <reference types="vite-plugin-svgr/client" />

interface ImportMetaEnv {
  readonly VITE_COMMENTARIA_APP_URL?: string;
  readonly VITE_TITLE_PAGES_MODE?: string;
  readonly VITE_REDIRECT_URL?: string;
}

interface ImportMeta {
  readonly env: ImportMetaEnv;
}
