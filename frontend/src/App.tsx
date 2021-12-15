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

export default function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <div className="shell">
        <header className="nav">
          <Link to="/" className="nav__brand">EduPath</Link>
          <nav>
            <Link to="/">Courses</Link>
            <Link to="/progress">Progress</Link>
          </nav>
        </header>
        <main className="container">
          <Switch>
            <Route exact path="/" component={CourseCatalog} />
            <Route path="/courses/:slug" component={LessonPlayer} />
            <Route path="/progress" component={ProgressDashboard} />
            <Redirect to="/" />
          </Switch>
        </main>
      </div>
    </QueryClientProvider>
  );
}
