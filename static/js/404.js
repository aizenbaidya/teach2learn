import rottenApple from "../img/rotten-apple/rotten-apple.webp";
import rottenApple2 from "../img/rotten-apple/rotten-apple-2.webp";
import rottenApple3 from "../img/rotten-apple/rotten-apple-3.webp";

const rottenAppleSprites = [rottenApple, rottenApple2, rottenApple3];
const rottenAppleImg = document.getElementById("rottenAppleImg");

let index = 0;

setInterval(() => {
    index += 1;
    rottenAppleImg.src = rottenAppleSprites[index % rottenAppleSprites.length];
}, 250);
