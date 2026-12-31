import "../../css/auth/auth-base.css";

const eyeButton = document.getElementById("eye-button");
const eyeIcon = document.getElementById("eye-icon");
const passwordInput = document.getElementById("password");

const eyeSlash = String.fromCharCode(0xea18);
const eye = String.fromCharCode(0xea17);

eyeButton.addEventListener("click", () => {
    const isTypePassword = passwordInput.type === "password";
    passwordInput.type = isTypePassword ? "text" : "password";
    eyeIcon.textContent = isTypePassword ? eyeSlash : eye;
});
