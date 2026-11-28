"use strict";

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("item-form");
  const titleInput = document.getElementById("item-title");
  const statusEl = document.getElementById("status-message");
  const loadingEl = document.getElementById("loading-state");
  const emptyEl = document.getElementById("empty-state");
  const listEl = document.getElementById("item-list");

  function setStatus(message, isError = false) {
    statusEl.textContent = message;
    statusEl.classList.toggle("is-error", isError);
  }

  function renderItems(items) {
    listEl.replaceChildren();
    loadingEl.hidden = true;
    emptyEl.hidden = items.length > 0;

    items.forEach((item, index) => {
      const li = document.createElement("li");
      li.className = "item-row";

      const span = document.createElement("span");
      span.textContent = item.title;

      const delBtn = document.createElement("button");
      delBtn.type = "button";
      delBtn.className = "delete-btn";
      delBtn.textContent = "Delete";
      delBtn.addEventListener("click", () => handleDelete(item.id, index));

      li.appendChild(span);
      li.appendChild(delBtn);
      listEl.appendChild(li);
    });
  }

  async function loadItems() {
    loadingEl.hidden = false;
    try {
      const res = await fetch("/api/items");
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.error || "Failed to load items.");
      }
      renderItems(data.items || []);
    } catch (err) {
      loadingEl.hidden = true;
      setStatus(err.message || "Error loading items.", true);
    }
  }

  async function handleDelete(id, deletedIndex) {
    setStatus("");
    try {
      const res = await fetch(`/api/items/${id}`, { method: "DELETE" });
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.error || "Failed to delete item.");
      }
      setStatus("Item deleted.");
      await loadItems();
      const remainingButtons = listEl.querySelectorAll(".delete-btn");
      if (remainingButtons.length > 0) {
        const targetIndex = Math.min(deletedIndex, remainingButtons.length - 1);
        remainingButtons[targetIndex].focus();
      } else {
        titleInput.focus();
      }
    } catch (err) {
      setStatus(err.message || "Error deleting item.", true);
    }
  }

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const title = titleInput.value.trim();
    if (!title) {
      setStatus("Please enter an item title.", true);
      return;
    }

    setStatus("Saving...");
    try {
      const res = await fetch("/api/items", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title }),
      });
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.error || "Failed to save item.");
      }
      titleInput.value = "";
      setStatus("Item saved.");
      await loadItems();
    } catch (err) {
      setStatus(err.message || "Error saving item.", true);
    }
  });

  loadItems();
});
