document.addEventListener("DOMContentLoaded", () => {
  const board = document.querySelector(".board");
  const columns = document.querySelectorAll(".column");

  // Function to save tasks to localStorage
  function saveTasks() {
    const tasks = {};
    columns.forEach((column) => {
      const columnId = column.id;
      const taskElements = column.querySelectorAll(".task");
      tasks[columnId] = Array.from(taskElements).map((task) => task.textContent);
    });
    localStorage.setItem("kanbanTasks", JSON.stringify(tasks));
  }

  // Function to load tasks from localStorage
  function loadTasks() {
    const savedTasks = localStorage.getItem("kanbanTasks");
    if (savedTasks) {
      const tasks = JSON.parse(savedTasks);
      for (const columnId in tasks) {
        const column = document.getElementById(columnId);
        if (column) {
          const tasksContainer = column.querySelector(".tasks");
          tasks[columnId].forEach((taskText) => {
            const taskElement = createTaskElement(taskText);
            tasksContainer.appendChild(taskElement);
          });
        }
      }
    }
  }

  // Function to create a new task element
  function createTaskElement(text) {
    const task = document.createElement("div");
    task.classList.add("task");
    task.setAttribute("draggable", "true");
    task.textContent = text;

    task.addEventListener("dragstart", dragStart);
    task.addEventListener("dragend", dragEnd);

    return task;
  }

  // Add task event listeners
  board.addEventListener("click", (e) => {
    if (e.target.tagName === "BUTTON" && e.target.closest(".add-task-form")) {
      const form = e.target.closest(".add-task-form");
      const input = form.querySelector('input[type="text"]');
      const tasksContainer = form.previousElementSibling;

      if (input.value.trim() !== "") {
        const task = createTaskElement(input.value.trim());
        tasksContainer.appendChild(task);
        input.value = "";
        saveTasks();
      }
    }
  });

  // Drag and drop functions
  let draggedTask = null;

  function dragStart(e) {
    draggedTask = e.target;
    setTimeout(() => {
      e.target.style.display = "none";
    }, 0);
  }

  function dragEnd(e) {
    e.target.style.display = "block";
    draggedTask = null;
    saveTasks();
  }

  window.allowDrop = function (e) {
    e.preventDefault();
  };

  window.drop = function (e) {
    e.preventDefault();
    const column = e.target.closest(".column");
    if (column && draggedTask) {
      const tasksContainer = column.querySelector(".tasks");
      tasksContainer.appendChild(draggedTask);
    }
  };

  // Load tasks on page load
  loadTasks();
});
