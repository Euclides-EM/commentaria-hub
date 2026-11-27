import {
  createBrowserRouter,
  createRoutesFromElements,
  Navigate,
  Route,
  RouterProvider,
} from "react-router-dom";
import { Gallery } from "./pages/Gallery.tsx";
import { Layout } from "./components/layout/Layout";
import { TourProvider } from "@reactour/tour";
import { tourSteps } from "./components/map/Tour.tsx";
import { PANE_COLOR_ALT } from "./utils/colors.ts";
import { Map } from "./pages/Map.tsx";
import { UpsertEdition } from "./pages/UpsertEdition.tsx";
import {
  CATALOGUE_ROUTE,
  DIAGRAMS_ROUTE,
  GALLERY_ROUTE,
  HOME_ROUTE,
  ITEM_EDIT_ROUTE,
  LEGACY_EDITIONS_ROUTE,
  MAP_ROUTE,
  PRESENTATION_ROUTE,
  TITLE_PAGES_ROUTE,
  TRENDS_ROUTE,
} from "./components/layout/routes.ts";
import { Catalogue } from "./pages/Catalogue.tsx";
import { Trends } from "./pages/trends/Trends.tsx";
import { Presentation } from "./pages/Presentation.tsx";
import { Diagrams } from "./pages/Diagrams.tsx";
import { useLocalStorage } from "usehooks-ts";
import { AuthContext } from "./contexts/Auth.ts";
import { inTitlePagesMode } from "./utils/mode.ts";
import { HomeCommentaria } from "./pages/HomeCommentaria.tsx";
import { getRouterBasename } from "./utils/basePath.ts";
import { configureHubApi } from "./api/hubApiConfig.ts";
import { NuqsAdapter } from "nuqs/adapters/react-router/v7";
import { FilterAppliedProvider } from "./contexts/FilterAppliedContext.tsx";
import { Sep24Page } from "./pages/sep24/Sep24Page.tsx";
import { Nov24Page } from "./pages/nov24/Nov24Page.tsx";
import { HerigoneMar26Page } from "./pages/herigone-mar26/HerigoneMar26Page.tsx";

const titlePagesRoutes = createRoutesFromElements(
  <Route
    element={
      <NuqsAdapter>
        <FilterAppliedProvider>
          <Layout />
        </FilterAppliedProvider>
      </NuqsAdapter>
    }
  >
    <Route
      path={TITLE_PAGES_ROUTE}
      element={<Gallery titlePagesModeOn={true} />}
    />
    <Route path="*" element={<Navigate replace to={TITLE_PAGES_ROUTE} />} />
  </Route>,
);

const defaultRoutes = createRoutesFromElements(
    <>
      <Route
        element={
          <NuqsAdapter>
            <FilterAppliedProvider>
              <Layout />
            </FilterAppliedProvider>
          </NuqsAdapter>
        }
      >
        <Route
          path={HOME_ROUTE}
          element={<HomeCommentaria />}
        />
        <Route
          path={GALLERY_ROUTE}
          element={<Gallery titlePagesModeOn={false} />}
        />
        <Route
          path={TITLE_PAGES_ROUTE}
          element={<Gallery titlePagesModeOn={true} />}
        />
        <Route
          path={LEGACY_EDITIONS_ROUTE}
          element={<Navigate replace to={GALLERY_ROUTE} />}
        />
        <Route path={CATALOGUE_ROUTE} element={<Catalogue />} />
        <Route path={TRENDS_ROUTE} element={<Trends />} />
        <Route path={PRESENTATION_ROUTE} element={<Presentation />} />
        <Route path={DIAGRAMS_ROUTE} element={<Diagrams />} />
        <Route path={ITEM_EDIT_ROUTE} element={<UpsertEdition />} />
        <Route
          path={MAP_ROUTE}
          element={
            <TourProvider
              steps={tourSteps}
              styles={{
                maskArea: (base) => ({ ...base, rx: 8 }),
                popover: (base) => ({
                  ...base,
                  "--reactour-accent": PANE_COLOR_ALT,
                  borderRadius: "0.5rem",
                }),
              }}
            >
              <Map />
            </TourProvider>
          }
        />
      </Route>
      <Route path="/sep24" element={<Sep24Page />} />
      <Route path="/nov24" element={<Nov24Page />} />
      <Route path="/herigone-mar26" element={<HerigoneMar26Page />} />
      <Route path="*" element={<Navigate replace to={HOME_ROUTE} />} />
    </>,
);

const router = createBrowserRouter(
  inTitlePagesMode() ? titlePagesRoutes : defaultRoutes,
  { basename: getRouterBasename() },
);

export function App() {
  const [authToken, setAuthToken] = useLocalStorage<string | null>(
    "resource-box-auth",
    null,
  );
  const titlePagesMode = inTitlePagesMode();
  configureHubApi(titlePagesMode ? null : authToken);

  return (
    <AuthContext.Provider
      value={
        titlePagesMode
          ? { token: null, setToken: () => {} }
          : { token: authToken, setToken: setAuthToken }
      }
    >
      <RouterProvider router={router} />
    </AuthContext.Provider>
  );
}
