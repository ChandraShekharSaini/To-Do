import React, { Suspense } from "react";
import { BrowserRouter, Route, Routes } from "react-router-dom";

const Home = React.lazy(() => import("../pages/Home"));
export default function AppRouter() {
  return (
    <BrowserRouter>
      <Suspense fallback={<p className="loading-page">Loading your tasks…</p>}>
        <Routes>
          <Route path="/" element={<Home />} />
        </Routes>
      </Suspense>
    </BrowserRouter>
  );
}
