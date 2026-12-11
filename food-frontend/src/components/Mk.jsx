import React, { useEffect, useState } from "react";
import API from "./api";

function Home() {
  const [restaurants, setRestaurants] = useState([]);

  useEffect(() => {
    API.get("restaurants/")
      .then(res => setRestaurants(res.data))
      .catch(err => console.log(err));
  }, []);

  return (
    <div>
      <h1>Restaurants</h1>
      {restaurants.map(r => (
        <div key={r.id}>
          <h3>{r.name}</h3>
          <p>{r.address}</p>
        </div>
      ))}
    </div>
  );
}

export default Home;