import React, { Suspense } from "react";
import { BrowserRouter, Route, Routes } from "react-router-dom";

const SignUpPage = React.lazy(() => import("../pages/SignUpPage"));
const LoginPage = React.lazy(() => import("../pages/LoginPage"));
const DashboardPage = React.lazy(() => import("../pages/DasbordPage"));
export default function AppRouter() {
  return (
    <BrowserRouter>
      <Suspense fallback={<div>Loading...</div>}>
        <Routes>
          <Route path="/" element={<SignUpPage />} />
          <Route path="/login" element={<LoginPage />} />
          <Route path="/dashboard" element={<DashboardPage />} />
        </Routes>
      </Suspense>
    </BrowserRouter>
  );
}
