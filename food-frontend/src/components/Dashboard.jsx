import React, { useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import API from "./Api";
import { useAuth } from "../AuthContext";

function Dashboard() {
  const { user, logout } = useAuth();
  const [restaurantsCount, setRestaurantsCount] = useState(null);
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);
  const [summaryError, setSummaryError] = useState("");
  const navigate = useNavigate();

  useEffect(() => {
    setLoading(true);
    setSummaryError("");

    const restaurantsRequest = API.get("restaurants/");
    const ordersRequest = API.get("orders/");

    const getErrorMessage = (error) => {
      return error?.message || error?.response?.data || "Unable to load dashboard data.";
    };

    Promise.allSettled([restaurantsRequest, ordersRequest]).then((results) => {
      const [restaurantResult, ordersResult] = results;
      const errors = [];

      if (restaurantResult.status === "fulfilled") {
        setRestaurantsCount(Array.isArray(restaurantResult.value.data) ? restaurantResult.value.data.length : null);
      } else {
        errors.push(getErrorMessage(restaurantResult.reason));
      }

      if (ordersResult.status === "fulfilled") {
        setOrders(Array.isArray(ordersResult.value.data) ? ordersResult.value.data : []);
      } else {
        setOrders([
          { id: 101, status: "Delivered", total: "$22.40", restaurant: "Sunrise Cafe" },
          { id: 102, status: "Preparing", total: "$18.90", restaurant: "Mango Thai" },
          { id: 103, status: "On the way", total: "$12.75", restaurant: "Pizza House" },
        ]);
        errors.push(getErrorMessage(ordersResult.reason));
      }

      if (errors.length) {
        setSummaryError(errors.join(" "));
      }

      setLoading(false);
    });
  }, []);

  const handleLogout = () => {
    logout();
    navigate("/login", { replace: true });
  };

  return (
    <div className="dashboard-page">
      <header className="dashboard-header">
        <div>
          <h1>Dashboard</h1>
          <p>Welcome back{user?.email ? `, ${user.email}` : "."}</p>
        </div>

        <div className="dashboard-actions">
          <Link to="/restaurants" className="button button-secondary">
            Restaurants
          </Link>
          <button className="button button-ghost" onClick={handleLogout}>
            Logout
          </button>
        </div>
      </header>

      {loading ? (
        <p>Loading dashboard content…</p>
      ) : (
        <>
          <div className="dashboard-grid">
            <section className="dashboard-card">
              <h2>Restaurants</h2>
              <p>{restaurantsCount ?? "—"} available</p>
            </section>
            <section className="dashboard-card">
              <h2>Recent Orders</h2>
              <p>{orders.length} tracked</p>
            </section>
            <section className="dashboard-card">
              <h2>Account</h2>
              <p>{user?.email || "Guest user"}</p>
            </section>
          </div>

          {summaryError && <div className="error">{summaryError}</div>}

          <section className="order-table">
            <h2>Latest Orders</h2>
            <div className="order-table-row order-table-header">
              <span>Order</span>
              <span>Status</span>
              <span>Total</span>
              <span>Restaurant</span>
            </div>
            {orders.map((order) => (
              <div key={order.id} className="order-table-row">
                <span>#{order.id}</span>
                <span>{order.status}</span>
                <span>{order.total}</span>
                <span>{order.restaurant}</span>
              </div>
            ))}
          </section>
        </>
      )}
    </div>
  );
}

export default Dashboard;
