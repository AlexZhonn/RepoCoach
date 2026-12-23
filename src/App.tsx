import { useState } from "react";
import reactLogo from "./assets/react.svg";
import { invoke } from "@tauri-apps/api/core";
import "./App.css";

function App() {
  const [question, setQuestion] = useState("");

  async function getQuestion(){
    setQuestion(await invoke<string>("get_question"));
  }

  return (
    <>
    <button onClick={getQuestion} /> 
    <h1>{question}</h1>

    </>
  );
}

export default App;
