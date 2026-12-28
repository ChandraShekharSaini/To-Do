import axios from "axios";
import { useState, type FormEvent } from "react";

type Todo = {
  id: number;
  todo: string;
};

const API_URL = "http://localhost:8080/api/v1";

function Home() {
  const [todos, setTodos] = useState<Todo[]>([]);
  const [inputValue, setInputValue] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [deletingId, setDeletingId] = useState<number | null>(null);
  const [errorMessage, setErrorMessage] = useState("");

  const submitHandler = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const todo = inputValue.trim();
    if (!todo || isSubmitting) return;

    setIsSubmitting(true);
    setErrorMessage("");
    try {
      const response = await axios.post<Todo>(`${API_URL}/save`, { todo });
      setTodos((currentTodos) => [...currentTodos, response.data]);
      setInputValue("");
    } catch (error) {
      setErrorMessage(
        axios.isAxiosError(error)
          ? error.response?.data?.detail ?? "Could not add the task. Check the API connection."
          : "Could not add the task.",
      );
    } finally {
      setIsSubmitting(false);
    }
  };

  const deleteTodo = async (todoId: number) => {
    if (deletingId !== null) return;

    setDeletingId(todoId);
    setErrorMessage("");
    try {
      await axios.delete(`${API_URL}/todos/${todoId}`);
      setTodos((currentTodos) =>
        currentTodos.filter((todo) => todo.id !== todoId),
      );
    } catch (error) {
      setErrorMessage(
        axios.isAxiosError(error)
          ? error.response?.data?.detail ?? "Could not delete the task."
          : "Could not delete the task.",
      );
    } finally {
      setDeletingId(null);
    }
  };

  return (
    <main className="page">
      <section className="todo-card">
        <h1>My To-Do List</h1>
        <form className="todo-form" onSubmit={submitHandler}>
          <label className="sr-only" htmlFor="todo-input">New task</label>
          <input
            id="todo-input"
            maxLength={255}
            placeholder="What do you need to do?"
            value={inputValue}
            onChange={(event) => setInputValue(event.target.value)}
          />
          <button type="submit" disabled={isSubmitting || !inputValue.trim()}>
            {isSubmitting ? "Adding…" : "Add"}
          </button>
        </form>

        {errorMessage && <p className="error" role="alert">{errorMessage}</p>}

        {todos.length === 0 ? (
          <p className="empty-message">No tasks yet. Add one above.</p>
        ) : (
          <ul className="todo-list">
            {todos.map((todo) => (
              <li className="todo-row" key={todo.id}>
                <span>{todo.todo}</span>
                <button
                  type="button"
                  disabled={deletingId !== null}
                  aria-label={`Delete ${todo.todo}`}
                  onClick={() => void deleteTodo(todo.id)}
                >
                  {deletingId === todo.id ? "Deleting…" : "Delete"}
                </button>
              </li>
            ))}
          </ul>
        )}
      </section>
    </main>
  );
}

export default Home;
