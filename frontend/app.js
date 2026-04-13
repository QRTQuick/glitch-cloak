// Glitch Clock Frontend - Vanilla JavaScript

class GlitchClock {
    constructor() {
        this.currentSection = 'overview';
        this.user = null;
        this.init();
    }

    async init() {
        try {
            // Wait for WASM to load (placeholder)
            await this.loadWASM();

            // Fetch user data
            await this.fetchUser();

            // Hide loading screen
            this.showMainContent();

            // Initialize navigation
            this.initNavigation();

            // Load initial data
            this.loadDashboardData();

        } catch (error) {
            console.error('Initialization failed:', error);
            this.showError('Failed to initialize Glitch Clock');
        }
    }

    async loadWASM() {
        // Placeholder for WASM loading
        // In real implementation: import('./pkg/glitch_clock_wasm.js')
        return new Promise(resolve => setTimeout(resolve, 2000));
    }

    async fetchUser() {
        // Placeholder for API call
        // const response = await fetch('/api/user/');
        // this.user = await response.json();
        this.user = { username: 'demo_user' };
    }

    showMainContent() {
        document.getElementById('loading-screen').classList.add('hidden');
        document.getElementById('main-content').classList.remove('hidden');
    }

    initNavigation() {
        const navBtns = document.querySelectorAll('.nav-btn');
        navBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                this.switchSection(btn.dataset.section);
            });
        });

        // Keyboard navigation (Cmd/Ctrl + K)
        document.addEventListener('keydown', (e) => {
            if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
                e.preventDefault();
                this.showCommandPalette();
            }
        });
    }

    switchSection(sectionId) {
        // Update navigation
        document.querySelectorAll('.nav-btn').forEach(btn => {
            btn.classList.remove('active');
        });
        document.querySelector(`[data-section="${sectionId}"]`).classList.add('active');

        // Update content
        document.querySelectorAll('.section').forEach(section => {
            section.classList.remove('active');
        });
        document.getElementById(sectionId).classList.add('active');

        this.currentSection = sectionId;
    }

    showCommandPalette() {
        // Placeholder for command palette
        alert('Command palette: Type to search...');
    }

    async loadDashboardData() {
        // Placeholder for loading dashboard data
        document.getElementById('last-deploy').textContent = '2024-01-15 10:30 UTC';
        document.getElementById('index-status').textContent = 'Valid (98%)';
    }

    showError(message) {
        // Simple error display
        alert(`Error: ${message}`);
    }
}

// OAuth handlers (placeholders)
function handleVercelOAuth() {
    // Redirect to Vercel OAuth
    window.location.href = '/api/oauth/vercel/';
}

function handleGoogleOAuth() {
    // Redirect to Google OAuth
    window.location.href = '/api/oauth/google/';
}

function handleGitHubOAuth() {
    // Redirect to GitHub OAuth
    window.location.href = '/api/oauth/github/';
}

// Initialize app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.glitchClock = new GlitchClock();

    // Attach OAuth handlers
    document.getElementById('link-vercel')?.addEventListener('click', handleVercelOAuth);
    document.getElementById('link-google')?.addEventListener('click', handleGoogleOAuth);
    document.getElementById('link-github')?.addEventListener('click', handleGitHubOAuth);
});