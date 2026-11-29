import "../../css/auth/auth-base.css";

const eyeButton = document.getElementById("eye-button");
const passwordInput = document.getElementById("password");
const eyeIcon = document.getElementById("eye-icon");

if (eyeButton) {
    eyeButton.addEventListener("click", () => {
        const isTypePassword = passwordInput.type === "password";
        passwordInput.type = isTypePassword ? "text" : "password";
        eyeIcon.textContent = isTypePassword
            ? String.fromCharCode(0xea18) // eye-slash
            : String.fromCharCode(0xea17); // eye
    });
}
