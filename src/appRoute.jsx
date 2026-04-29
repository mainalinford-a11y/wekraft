import { Route, Routes } from "react-router-dom";
import Layout from "./components/Layout";
import Home from "./pages/Home";
import About from "./pages/About";
import Toolkit from "./pages/Toolkit";
import Skillseed from "./pages/Skillseed";
import Quiz from "./pages/Quiz";
import QuizAge from "./pages/QuizAge";
import Contact from "./pages/Contact";

const AppRoute = () => {
  return (
    <>
      <Layout>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/about-us" element={<About />} />
          <Route path="/our-toolkit" element={<Toolkit />} />
          <Route path="/skillseed" element={<Skillseed />} />
          <Route path="/quiz" element={<Quiz />} />
          <Route path="/quiz/:age" element={<QuizAge />} />
          <Route path="/contact-us" element={<Contact />} />
        </Routes>
      </Layout>
    </>
  );
};

export default AppRoute;
