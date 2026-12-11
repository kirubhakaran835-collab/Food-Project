import axios from "axios";

const HOST_URL = process.env.REACT_APP_API_BASE_URL || "http://127.0.0.1:8000/";

const API = axios.create({
  baseURL: HOST_URL,
  timeout: 15000,
  headers: {
    "Content-Type": "application/json",
    Accept: "application/json",
  },
});

API.interceptors.response.use(
  (response) => response,
  (error) => {
    if (!error.response) {
      error.message = `Network error: unable to reach API at ${HOST_URL}`;
    }
    return Promise.reject(error);
  }
);

export default API;