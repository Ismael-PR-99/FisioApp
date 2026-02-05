import { Routes, Route, Navigate } from "react-router-dom";
import Login from "./pages/Login.jsx";
import Register from "./pages/Register.jsx";
import Patients from "./pages/Patients.jsx";
import PatientPortal from "./pages/PatientPortal.jsx";
import Layout from "./components/Layout.jsx";
import { getToken, getUserRole } from "./lib/auth.js";

const RequireAuth = ({ children }) => {
  const token = getToken();
  if (!token) {
    return <Navigate to="/login" replace />;
  }
  return children;
};

const RoleDashboard = () => {
  const role = getUserRole();
  if (role === "doctor") return <Patients />;
  return <PatientPortal />;
};

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />
      <Route
        path="/"
        element={
          <RequireAuth>
            <Layout />
          </RequireAuth>
        }
      >
        <Route index element={<RoleDashboard />} />
      </Route>
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
