import React from "react";
import { QueryClient, QueryClientProvider } from "react-query";
import { Link, Redirect, Route, Switch } from "react-router-dom";

import { CourseCatalog } from "./components/CourseCatalog";
import { LessonPlayer } from "./components/LessonPlayer";
import { ProgressDashboard } from "./components/ProgressDashboard";

const queryClient = new QueryClient({
  defaultOptions: {
    queries: { staleTime: 60000, retry: 1 },
  },
});
