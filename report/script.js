/* ==========================================================
   SYNOME REPORT
   Version 1.0
========================================================== */


/* ==========================================================
   Theme Toggle
========================================================== */

const body = document.body;

const themeButton = document.getElementById(

    "theme-toggle"

);

const savedTheme = localStorage.getItem(

    "synome-theme"

);

if(savedTheme){

    body.className = savedTheme;

    updateThemeButton();

}

themeButton.addEventListener(

    "click",

    () => {

        body.classList.toggle(

            "dark"

        );

        localStorage.setItem(

            "synome-theme",

            body.className

        );

        updateThemeButton();

    }

);

function updateThemeButton(){

    if(

        body.classList.contains(

            "dark"

        )

    ){

        themeButton.innerHTML =

            "☀ Light Mode";

    }

    else{

        themeButton.innerHTML =

            "🌙 Dark Mode";

    }

}


/* ==========================================================
   Scroll Progress Bar
========================================================== */

const progressBar = document.getElementById(

    "progress-bar"

);

window.addEventListener(

    "scroll",

    () => {

        const totalHeight =

            document.body.scrollHeight

            -

            window.innerHeight;

        const progress =

            window.scrollY

            /

            totalHeight

            *

            100;

        progressBar.style.width =

            progress + "%";

    }

);


/* ==========================================================
   Active Sidebar
========================================================== */

const sections = document.querySelectorAll(

    "section"

);

const navLinks = document.querySelectorAll(

    ".sidebar a"

);

window.addEventListener(

    "scroll",

    () => {

        let current = "";

        sections.forEach(

            section => {

                const top =

                    section.offsetTop

                    -150;

                if(

                    scrollY >= top

                ){

                    current =

                        section.id;

                }

            }

        );

        navLinks.forEach(

            link => {

                link.classList.remove(

                    "active"

                );

                if(

                    link.getAttribute(

                        "href"

                    )

                    ===

                    "#" + current

                ){

                    link.classList.add(

                        "active"

                    );

                }

            }

        );

    }

);


/* ==========================================================
   Image Viewer
========================================================== */

const modal = document.getElementById(

    "image-modal"

);

const modalImage = document.getElementById(

    "modal-image"

);

const closeModal = document.getElementById(

    "close-modal"

);

document.querySelectorAll(

    ".zoomable"

).forEach(

    image => {

        image.addEventListener(

            "click",

            () => {

                modal.style.display =

                    "flex";

                modalImage.src =

                    image.src;

            }

        );

    }

);

closeModal.onclick = () => {

    modal.style.display =

        "none";

};

modal.onclick = (e) => {

    if(

        e.target === modal

    ){

        modal.style.display =

            "none";

    }

};


/* ==========================================================
   Fade Animation
========================================================== */

const observer = new IntersectionObserver(

    entries => {

        entries.forEach(

            entry => {

                if(

                    entry.isIntersecting

                ){

                    entry.target.classList.add(

                        "visible"

                    );

                }

            }

        );

    },

    {

        threshold:0.15

    }

);

document.querySelectorAll(

    ".section"

).forEach(

    section => {

        observer.observe(

            section

        );

    }

);


/* ==========================================================
   Counter Animation
========================================================== */

const counters = document.querySelectorAll(

    ".card h2"

);

counters.forEach(

    counter => {

        const value =

            parseInt(

                counter.innerText

            );

        if(

            isNaN(value)

        ){

            return;

        }

        let current = 0;

        const speed =

            value

            /

            60;

        function update(){

            current += speed;

            if(

                current < value

            ){

                counter.innerText =

                    Math.floor(

                        current

                    );

                requestAnimationFrame(

                    update

                );

            }

            else{

                counter.innerText =

                    value;

            }

        }

        update();

    }

);


/* ==========================================================
   Back To Top
========================================================== */

const button = document.createElement(

    "button"

);

button.innerHTML =

    "↑";

button.id =

    "topButton";

document.body.appendChild(

    button

);

button.onclick = () => {

    window.scrollTo({

        top:0,

        behavior:"smooth"

    });

};

window.addEventListener(

    "scroll",

    () => {

        if(

            window.scrollY > 500

        ){

            button.style.opacity =

                "1";

        }

        else{

            button.style.opacity =

                "0";

        }

    }

);