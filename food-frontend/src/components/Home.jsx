import React, { useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import API from "./Api";
import { useAuth } from "../AuthContext";

function Home() {
  const [restaurants, setRestaurants] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const { logout } = useAuth();
  const navigate = useNavigate();

  useEffect(() => {
    setLoading(true);
    setError(null);

    API.get("restaurants/")
      .then((res) => setRestaurants(res.data))
      .catch((err) => {
        console.error(err);
        setError(err.message || err.response?.data || "Unable to load restaurants");
      })
      .finally(() => setLoading(false));
  }, []);

  const handleLogout = () => {
    logout();
    navigate("/login", { replace: true });
  };

  return (
    <div className="home-page">
      <header className="home-header">
        <div>
          <h1>Food Delivery</h1>
          <p>Browse restaurants and start your order.</p>
        </div>
        <div className="header-actions">
          <Link to="/dashboard" className="button button-secondary">
            Dashboard
          </Link>
          <button className="button button-ghost" onClick={handleLogout}>
            Logout
          </button>
        </div>
      </header>

      {loading ? (
        <p>Loading restaurants...</p>
      ) : error ? (
        <p className="error">{error}</p>
      ) : restaurants.length ? (
        <div className="restaurant-list">
          {restaurants.map((restaurant) => (
            <article key={restaurant.id} className="restaurant-card">
              <h2>{restaurant.name}</h2>
              {restaurant.cuisine && <p>Cuisine: {restaurant.cuisine}</p>}
              <p>{restaurant.address}</p>
              {restaurant.rating && <p>Rating: {restaurant.rating}</p>}
            </article>
          ))}
        </div>
      ) : (
        <p>No restaurants found.</p>
      )}
    </div>
  );
}

export default Home;
