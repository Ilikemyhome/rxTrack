import "./styles/dashboard.css";
// import "./App.css";

import React from "react";
import { BrowserRouter as Router, Routes, Route, useNavigate } from "react-router-dom";

import PatientDashboard from "./components/PatientDashboard";
import Login from "./components/Login";
import Signup from "./components/Signup";

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Login />} />
        <Route path="/signup" element={<Signup />} />
        <Route path="/login" element={<Login />} />
        <Route path="/dashboard" element={<PatientDashboardWrapper />} />
      </Routes>
    </Router>
  );
}

export default App;


function PatientDashboardWrapper() {
  const [data, setData] = React.useState<any>(null);
  const navigate = useNavigate();

  React.useEffect(() => {

    const token = 
      localStorage.getItem("authToken") ||
      sessionStorage.getItem("authToken");

    const patientId = 

      localStorage.getItem("patientId") ||
      sessionStorage.getItem("patientId");

    if (!patientId) {
          setData({
            has_patient: false
          });
          return;
        }
    if (!token) {
      console.log("No token found");
      navigate("/");
      return;
    }
   
    fetch(`http://localhost:8000/api/patients/${patientId}/dashboard/`, {
      headers: {
        Authorization: `Token ${token}`,
      }
    })
      .then((res) => res.json())
      .then((json) => setData(json))
      .catch((error) => console.error("Error fetching dashboard data:", error));
  }, [navigate]);


  if (!data) {
  return <p>Loading...</p>;
  }

  if (data.has_patient === false) {
    return (
      <div className="empty-dashboard">
        <h2>Welcome to rxTrack!!</h2>

        <p>
          We don't have any prescription information
          linked to your account yet.
        </p>

        <p>
          If you recently created your account,
          your pharmacy profile may still need
          to be connected.
        </p>

        <p>
          Contact your pharmacy if you believe
          this account should already contain
          prescription information.
        </p>
        <button className="primary-button" onClick={() => navigate("/login")}>Back to Login</button>
      </div>
    );
  };

  return (
    <PatientDashboard />
  );
}
