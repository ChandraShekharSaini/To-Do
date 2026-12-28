import axios from "axios";
import { useState, type ChangeEvent, type FormEvent } from "react";

type TodoResponse = {
  id: number;
  todo: string;
  user_id: number | null;
  completed: boolean;
  created_at: string;
  updated_at: string;
};

const SAVE_TODO_URL = "http://localhost:8080/api/v1/save";
const DELETE_TODO_URL = "http://localhost:8080/api/v1/todos";

function DashboardPage() {
  const [inputValue, setInputValue] = useState("");
  const [toDoList, setToDoList] = useState<TodoResponse[]>([]);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [deletingTodoId, setDeletingTodoId] = useState<number | null>(null);
  const [errorMessage, setErrorMessage] = useState("");
  const [successMessage, setSuccessMessage] = useState("");

  const changeHandler = (event: ChangeEvent<HTMLInputElement>) => {
    setInputValue(event.target.value);
    setSuccessMessage("");
  };

  const submitHandler = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const todo = inputValue.trim();
    if (!todo || isSubmitting) return;

    setIsSubmitting(true);
    setErrorMessage("");
    setSuccessMessage("");

    try {
      const response = await axios.post<TodoResponse>(SAVE_TODO_URL, {
        todo,
      });

      console.log(response);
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

  const deleteHandler = async (todoId: number) => {
    if (deletingTodoId !== null) return;

    setDeletingTodoId(todoId);
    setErrorMessage("");
    setSuccessMessage("");

    try {
      await axios.delete(`${DELETE_TODO_URL}/${todoId}`);
      setToDoList((currentTodos) =>
        currentTodos.filter((todo) => todo.id !== todoId),
      );
      setSuccessMessage("To-do deleted successfully.");
    } catch (error) {
      setErrorMessage(
        error instanceof Error ? error.message : "Unable to delete the to-do.",
      );
    } finally {
      setDeletingTodoId(null);
    }
  };

  return (
    <main className="todo-app">
      <section className="todo-card">
        <h1>My To-Do List</h1>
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
          <button type="submit" disabled={isSubmitting || !inputValue.trim()}>
            {isSubmitting ? "Submitting…" : "Add"}
          </button>
        </form>

        {errorMessage && <p role="alert">{errorMessage}</p>}
        {successMessage && <p role="status">{successMessage}</p>}

        <ul
          className="todo-list"
          style={{ display: "flex", flexDirection: "column", gap: "0.5rem" }}
        >
          {toDoList.map((todo) => (
            <li
              style={{
                display: "flex",
                alignItems: "center",
                justifyContent: "space-between",
                gap: "10px",
                padding: "0.75rem",
              }}
              key={todo.id}
            >
              <div className="todo-title">{todo.todo}</div>
              <button
                type="button"
                onClick={() => deleteHandler(todo.id)}
                disabled={deletingTodoId !== null}
                aria-label={`Delete ${todo.todo}`}
              >
                {deletingTodoId === todo.id ? "Deleting…" : "Delete"}
              </button>
            </li>
          ))}
        </ul>
      </section>
    </main>
  );
}

export default DashboardPage;
