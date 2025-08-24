
document.addEventListener('DOMContentLoaded', function() {

// ==============================================
// --- Hamburger Menu Toggle ---
// Controls the opening and closing of the mobile navigation overlay.
// ==============================================
const hamburgerMenu = document.querySelector('.hamburger-menu');
// Assuming your mobile navigation overlay has the ID 'mobileOverlayNav'
const mobileNavOverlay = document.getElementById('mobileOverlayNav');
const closeNavBtn = document.querySelector('#mobileOverlayNav .closebtn'); // Selector for the close button inside overlay
const body = document.body;

if (hamburgerMenu && mobileNavOverlay && closeNavBtn) {
// Open mobile navigation
hamburgerMenu.addEventListener('click', function() {
    mobileNavOverlay.style.width = '100%'; // Make overlay visible
    body.classList.add('no-scroll'); // Prevent background scroll
});

// Close mobile navigation
closeNavBtn.addEventListener('click', function() {
    mobileNavOverlay.style.width = '0%'; // Hide overlay
    body.classList.remove('no-scroll'); // Re-enable background scroll
});

// Close mobile nav when a link inside it is clicked
// This allows the default link behavior (page load) to happen AFTER closing the menu
mobileNavOverlay.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', function() {
        mobileNavOverlay.style.width = '0%';
        body.classList.remove('no-scroll');
        // No e.preventDefault() here, so the link will navigate normally
    });
});
}

// ==============================================
// --- Scroll-triggered Animations (Generic) ---
// Adds 'in-view' class to elements with 'animate-on-scroll' when visible.
// ==============================================
const animateElements = document.querySelectorAll('.animate-on-scroll');
const animationObserverOptions = {
root: null, // relative to the viewport
rootMargin: '0px',
threshold: 0.1 // When 10% of the element is visible
};

const animationObserver = new IntersectionObserver((entries, obs) => {
entries.forEach(entry => {
    if (entry.isIntersecting) {
        entry.target.classList.add('in-view');
        obs.unobserve(entry.target); // Stop observing once animated
    }
});
}, animationObserverOptions);

// Initial call for all elements on page load
animateElements.forEach(el => {
animationObserver.observe(el);
});


// ==============================================
// --- Impact Statistics Count-Up Animation ---
// Animates numbers and progress bars when the section comes into view.
// This runs once per page load when the section becomes visible.
// ==============================================
const impactStatsSection = document.getElementById('impact-stats');

if (impactStatsSection) {
const impactStatCards = impactStatsSection.querySelectorAll('.impact-stat-card');
let hasAnimatedImpactStats = false; // Flag to ensure animation runs only once per page load

const animateNumbersAndBars = () => {
    impactStatCards.forEach(card => {
        const numberElement = card.querySelector('.number.count-up');
        const progressBar = card.querySelector('.progress-bar');
        const percentageText = card.querySelector('.percentage-text');

        if (!numberElement || !progressBar || !percentageText) {
            console.warn("Missing elements in impact stat card, skipping animation:", card);
            return;
        }

        const target = parseInt(numberElement.dataset.target);
        const total = parseInt(numberElement.dataset.total);
        const barPercentage = parseInt(progressBar.dataset.percentage);
        const duration = 2000; // 2 seconds for animation
        let startTime = null;

        // Animate the number
        const animateCount = (currentTime) => {
            if (!startTime) startTime = currentTime;
            const progress = Math.min((currentTime - startTime) / duration, 1);
            const currentValue = Math.floor(progress * target);
            numberElement.textContent = currentValue.toLocaleString(); // Format with commas

            // Update percentage text during count-up
            const currentCalculatedPercentage = Math.floor((currentValue / total) * 100);
            percentageText.textContent = `${currentCalculatedPercentage}% of Target`;

            if (progress < 1) {
                requestAnimationFrame(animateCount);
            } else {
                // Ensure final value is exact target
                numberElement.textContent = target.toLocaleString();
                // Ensure final percentage is exact data-percentage
                percentageText.textContent = `${barPercentage}% of Target`;
            }
        };
        requestAnimationFrame(animateCount);

        // Animate the progress bar
        progressBar.style.width = `${barPercentage}%`; // Trigger CSS transition
    });
};

// Use Intersection Observer to trigger animation when section is in view
const impactStatsObserverOptions = {
    root: null,
    rootMargin: '0px',
    threshold: 0.5 // Trigger when 50% of the section is visible
};

const impactStatsObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
        if (entry.isIntersecting && !hasAnimatedImpactStats) {
            animateNumbersAndBars(); // Call the combined animation function
            hasAnimatedImpactStats = true; // Set flag to true after animation
            observer.unobserve(entry.target); // Stop observing once animated
        }
    });
}, impactStatsObserverOptions);

impactStatsObserver.observe(impactStatsSection);
}

// ==============================================
// --- Footer Current Year ---
// Dynamically updates the year in the footer.
// ==============================================
const currentYearSpan = document.getElementById('current-year');
if (currentYearSpan) {
currentYearSpan.textContent = new Date().getFullYear();
}

}); // End of DOMContentLoaded
