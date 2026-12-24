import axios from "axios";
import { useEffect, useState, type ChangeEvent, type FormEvent } from "react";
import { Link } from "react-router-dom";

type TodoResponse = {
  id: number;
  todo: string;
  user_id: number | null;
  completed: boolean;
  created_at: string;
  updated_at: string;
};

const API_BASE_URL = "http://localhost:8080/api/v1";

function readUserId(): number | null {
  const storedId = localStorage.getItem("todoUserId");
  if (!storedId) return null;

  const userId = Number(storedId);
  return Number.isSafeInteger(userId) && userId > 0 ? userId : null;
}

function DashboardPage() {
  const [userId] = useState(readUserId);
  const [inputValue, setInputValue] = useState("");
  const [toDoList, setToDoList] = useState<TodoResponse[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [errorMessage, setErrorMessage] = useState("");
  const [successMessage, setSuccessMessage] = useState("");

  useEffect(() => {
    if (userId === null) return;

    let active = true;
    const loadTodos = async () => {
      setIsLoading(true);
      try {
        const response = await axios.get<TodoResponse[]>(
          `${API_BASE_URL}/users/${userId}/todos`,
        );
        if (active) setToDoList(response.data);
      } catch (error) {
        if (active) {
          setErrorMessage(
            error instanceof Error ? error.message : "Unable to load to-dos.",
          );
        }
      } finally {
        if (active) setIsLoading(false);
      }
    };

    void loadTodos();
    return () => {
      active = false;
    };
  }, [userId]);

  const changeHandler = (event: ChangeEvent<HTMLInputElement>) => {
    setInputValue(event.target.value);
    setSuccessMessage("");
  };

  const submitHandler = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const todo = inputValue.trim();
    if (!todo || isSubmitting) return;
    if (userId === null) {
      setErrorMessage("Sign up before adding to-dos.");
      return;
    }

    setIsSubmitting(true);
    setErrorMessage("");
    setSuccessMessage("");

    try {
      const response = await axios.post<TodoResponse>(
        `${API_BASE_URL}/save`,
        { user_id: userId, todo },
      );
      setToDoList((currentTodos) => [...currentTodos, response.data]);
      setInputValue("");
      setSuccessMessage("To-do added successfully.");
    } catch (error) {
      setErrorMessage(
        error instanceof Error ? error.message : "Unable to save the to-do.",
      );
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <main className="todo-app">
      <section className="todo-card">
        <h1>My To-Do List</h1>
        {userId === null ? (
          <p role="alert">
            Sign up before managing to-dos. <Link to="/">Sign up</Link>
          </p>
        ) : (
          <>
            <form className="todo-form" onSubmit={submitHandler}>
              <label className="sr-only" htmlFor="todo-input">
                Add a to-do
              </label>
              <input
                id="todo-input"
                type="text"
                placeholder="Add To Do"
                value={inputValue}
                onChange={changeHandler}
              />
              <button
                type="submit"
                disabled={isSubmitting || !inputValue.trim()}
              >
                {isSubmitting ? "Submitting…" : "Add"}
              </button>
            </form>

            {errorMessage && <p role="alert">{errorMessage}</p>}
            {successMessage && <p role="status">{successMessage}</p>}
            {isLoading && <p role="status">Loading to-dos...</p>}

            <ul className="todo-list">
              {toDoList.map((todo) => (
                <li className="todo-item" key={todo.id}>
                  <span className="todo-title">{todo.todo}</span>
                </li>
              ))}
            </ul>
          </>
        )}
      </section>
    </main>
  );
}

export default DashboardPage;
