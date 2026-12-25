const menuButton = document.querySelector(".menu-toggle");
const navigation = document.querySelector(".nav-links");

// Open and close the mobile navigation menu.
menuButton.addEventListener("click", () => {
  const isOpen = navigation.classList.toggle("open");
  menuButton.setAttribute("aria-expanded", isOpen);
  menuButton.textContent = isOpen ? "×" : "☰";
});

// Close the menu after someone chooses a section.
navigation.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    navigation.classList.remove("open");
    menuButton.setAttribute("aria-expanded", "false");
    menuButton.textContent = "☰";
  });
});

// Small console message — useful while learning JavaScript.
console.log("Portfolio loaded. Welcome!");
