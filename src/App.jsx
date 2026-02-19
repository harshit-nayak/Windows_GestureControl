import { BrowserRouter, Routes, Route } from "react-router-dom";
import Layout from "./components/Layout";
import Dashboard from "./pages/Dashboard";
import GesturesPage from "./pages/GesturesPage";
import StatsPage from "./pages/StatsPage";
import ModelsPage from "./pages/ModelsPage";

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<Dashboard />} />
          <Route path="gestures" element={<GesturesPage />} />
          <Route path="stats" element={<StatsPage />} />
          <Route path="models" element={<ModelsPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}
