
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "./index.css";
import App from "./App.jsx";
import CustomerChat from "./CustomerChat.jsx";

const isCustomerPage = window.location.pathname === "/customer";

createRoot(document.getElementById("root")).render(
  <StrictMode>
    {isCustomerPage ? <CustomerChat /> : <App />}
  </StrictMode>
);
