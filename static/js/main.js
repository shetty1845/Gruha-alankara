/**
 * Gruha Alankara - AI Interior Stylist
 * Main JavaScript for Frontend Interactions
 */

// ==========================================
// Global State Management
// ==========================================
const AppState = {
    currentDesign: null,
    analysisData: null,
    isLoading: false,
    
    setCurrentDesign(design) {
        this.currentDesign = design;
        sessionStorage.setItem('currentDesign', JSON.stringify(design));
    },
    
    getCurrentDesign() {
        if (!this.currentDesign) {
            const stored = sessionStorage.getItem('currentDesign');
            this.currentDesign = stored ? JSON.parse(stored) : null;
        }
        return this.currentDesign;
    },
    
    setAnalysisData(data) {
        this.analysisData = data;
        sessionStorage.setItem('analysisData', JSON.stringify(data));
    },
    
    getAnalysisData() {
        if (!this.analysisData) {
            const stored = sessionStorage.getItem('analysisData');
            this.analysisData = stored ? JSON.parse(stored) : null;
        }
        return this.analysisData;
    }
};

// ==========================================
// Utility Functions
// ==========================================
const Utils = {
    /**
     * Show loading overlay
     */
    showLoading(message = 'Loading...') {
        const overlay = document.getElementById('loadingOverlay');
        if (overlay) {
            const text = overlay.querySelector('p');
            if (text) text.textContent = message;
            overlay.style.display = 'flex';
        }
        AppState.isLoading = true;
    },
    
    /**
     * Hide loading overlay
     */
    hideLoading() {
        const overlay = document.getElementById('loadingOverlay');
        if (overlay) {
            overlay.style.display = 'none';
        }
        AppState.isLoading = false;
    },
    
    /**
     * Show notification toast
     */
    showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.textContent = message;
        
        Object.assign(notification.style, {
            position: 'fixed',
            top: '100px',
            right: '20px',
            padding: '1rem 1.5rem',
            borderRadius: '12px',
            background: type === 'success' ? 'linear-gradient(135deg, #4ade80, #22c55e)' :
                       type === 'error' ? 'linear-gradient(135deg, #ef4444, #dc2626)' :
                       'linear-gradient(135deg, #667eea, #764ba2)',
            color: 'white',
            fontWeight: '600',
            boxShadow: '0 8px 32px rgba(0, 0, 0, 0.5)',
            zIndex: '10000',
            animation: 'slideIn 0.3s ease',
            maxWidth: '400px'
        });
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.style.animation = 'slideOut 0.3s ease';
            setTimeout(() => notification.remove(), 300);
        }, 3000);
    },
    
    /**
     * Format currency
     */
    formatCurrency(amount) {
        return new Intl.NumberFormat('en-US', {
            style: 'currency',
            currency: 'USD',
            minimumFractionDigits: 0,
            maximumFractionDigits: 0
        }).format(amount);
    },
    
    /**
     * Debounce function
     */
    debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    },
    
    /**
     * Make API request
     */
    async apiRequest(url, options = {}) {
        try {
            const response = await fetch(url, {
                ...options,
                headers: {
                    'Content-Type': 'application/json',
                    ...options.headers
                }
            });
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('API Request failed:', error);
            throw error;
        }
    }
};

// ==========================================
// Animation Observer
// ==========================================
const AnimationObserver = {
    init() {
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('animate-visible');
                    
                    // Add stagger effect to children
                    const children = entry.target.querySelectorAll('.feature-card, .catalog-card');
                    children.forEach((child, index) => {
                        setTimeout(() => {
                            child.style.opacity = '1';
                            child.style.transform = 'translateY(0)';
                        }, index * 100);
                    });
                }
            });
        }, observerOptions);
        
        // Observe all elements with animation classes
        document.querySelectorAll('.animate-slide-up, .animate-fade-in').forEach(el => {
            observer.observe(el);
        });
    }
};

// ==========================================
// Smooth Scroll
// ==========================================
const SmoothScroll = {
    init() {
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
    }
};

// ==========================================
// Navigation Active State
// ==========================================
const Navigation = {
    init() {
        const currentPath = window.location.pathname;
        document.querySelectorAll('.nav-link').forEach(link => {
            if (link.getAttribute('href') === currentPath) {
                link.style.color = 'var(--text-primary)';
                link.style.background = 'rgba(102, 126, 234, 0.1)';
            }
        });
    }
};

// ==========================================
// Card Interactions
// ==========================================
const CardInteractions = {
    init() {
        // Add hover sound effect (optional)
        document.querySelectorAll('.feature-card, .catalog-card, .style-card').forEach(card => {
            card.addEventListener('mouseenter', function() {
                this.style.transform = 'translateY(-10px) scale(1.02)';
            });
            
            card.addEventListener('mouseleave', function() {
                this.style.transform = 'translateY(0) scale(1)';
            });
        });
    }
};

// ==========================================
// File Upload Handler
// ==========================================
class FileUploadHandler {
    constructor(inputId, previewId, uploadAreaId) {
        this.input = document.getElementById(inputId);
        this.preview = document.getElementById(previewId);
        this.uploadArea = document.getElementById(uploadAreaId);
        this.file = null;
        
        if (this.input && this.uploadArea) {
            this.init();
        }
    }
    
    init() {
        // Click to upload
        this.uploadArea.addEventListener('click', () => {
            if (!this.preview || this.preview.style.display === 'none') {
                this.input.click();
            }
        });
        
        // File input change
        this.input.addEventListener('change', (e) => {
            this.handleFile(e.target.files[0]);
        });
        
        // Drag and drop
        this.uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            this.uploadArea.classList.add('drag-over');
        });
        
        this.uploadArea.addEventListener('dragleave', () => {
            this.uploadArea.classList.remove('drag-over');
        });
        
        this.uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            this.uploadArea.classList.remove('drag-over');
            this.handleFile(e.dataTransfer.files[0]);
        });
    }
    
    handleFile(file) {
        if (!file || !file.type.startsWith('image/')) {
            Utils.showNotification('Please upload a valid image file', 'error');
            return;
        }
        
        this.file = file;
        const reader = new FileReader();
        
        reader.onload = (e) => {
            if (this.preview) {
                const img = this.preview.querySelector('img');
                if (img) {
                    img.src = e.target.result;
                    this.uploadArea.style.display = 'none';
                    this.preview.style.display = 'block';
                }
            }
            
            // Enable analyze button
            const analyzeBtn = document.getElementById('analyzeBtn');
            if (analyzeBtn) {
                analyzeBtn.disabled = false;
            }
        };
        
        reader.readAsDataURL(file);
    }
    
    reset() {
        this.file = null;
        this.input.value = '';
        if (this.preview && this.uploadArea) {
            this.uploadArea.style.display = 'flex';
            this.preview.style.display = 'none';
        }
        
        const analyzeBtn = document.getElementById('analyzeBtn');
        if (analyzeBtn) {
            analyzeBtn.disabled = true;
        }
    }
    
    getFile() {
        return this.file;
    }
}

// ==========================================
// Form Validation
// ==========================================
const FormValidation = {
    validateEmail(email) {
        const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return re.test(email);
    },
    
    validateNumber(num, min = 0, max = Infinity) {
        const number = parseFloat(num);
        return !isNaN(number) && number >= min && number <= max;
    },
    
    validateRequired(value) {
        return value !== null && value !== undefined && value.toString().trim() !== '';
    }
};

// ==========================================
// Local Storage Helper
// ==========================================
const Storage = {
    set(key, value) {
        try {
            localStorage.setItem(key, JSON.stringify(value));
            return true;
        } catch (e) {
            console.error('Storage set error:', e);
            return false;
        }
    },
    
    get(key) {
        try {
            const item = localStorage.getItem(key);
            return item ? JSON.parse(item) : null;
        } catch (e) {
            console.error('Storage get error:', e);
            return null;
        }
    },
    
    remove(key) {
        try {
            localStorage.removeItem(key);
            return true;
        } catch (e) {
            console.error('Storage remove error:', e);
            return false;
        }
    },
    
    clear() {
        try {
            localStorage.clear();
            return true;
        } catch (e) {
            console.error('Storage clear error:', e);
            return false;
        }
    }
};

// ==========================================
// Theme Switcher (Optional)
// ==========================================
const ThemeManager = {
    currentTheme: 'dark',
    
    init() {
        const savedTheme = Storage.get('theme') || 'dark';
        this.setTheme(savedTheme);
    },
    
    setTheme(theme) {
        this.currentTheme = theme;
        document.documentElement.setAttribute('data-theme', theme);
        Storage.set('theme', theme);
    },
    
    toggleTheme() {
        const newTheme = this.currentTheme === 'dark' ? 'light' : 'dark';
        this.setTheme(newTheme);
    }
};

// ==========================================
// Keyboard Shortcuts
// ==========================================
const KeyboardShortcuts = {
    init() {
        document.addEventListener('keydown', (e) => {
            // Ctrl/Cmd + K: Focus search
            if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
                e.preventDefault();
                const searchInput = document.querySelector('input[type="search"]');
                if (searchInput) searchInput.focus();
            }
            
            // Escape: Close modals/overlays
            if (e.key === 'Escape') {
                const overlay = document.getElementById('loadingOverlay');
                if (overlay && overlay.style.display === 'flex') {
                    Utils.hideLoading();
                }
            }
        });
    }
};

// ==========================================
// Performance Monitoring
// ==========================================
const Performance = {
    marks: {},
    
    mark(name) {
        this.marks[name] = performance.now();
    },
    
    measure(startMark, endMark) {
        if (this.marks[startMark] && this.marks[endMark]) {
            const duration = this.marks[endMark] - this.marks[startMark];
            console.log(`Performance: ${startMark} to ${endMark} took ${duration.toFixed(2)}ms`);
            return duration;
        }
        return null;
    }
};

// ==========================================
// Error Handler
// ==========================================
window.addEventListener('error', (e) => {
    console.error('Global error:', e.error);
    Utils.showNotification('An error occurred. Please try again.', 'error');
});

window.addEventListener('unhandledrejection', (e) => {
    console.error('Unhandled promise rejection:', e.reason);
    Utils.showNotification('An error occurred. Please try again.', 'error');
});

// ==========================================
// Initialize on DOM Ready
// ==========================================
document.addEventListener('DOMContentLoaded', () => {
    Performance.mark('init-start');
    
    // Initialize all modules
    Navigation.init();
    AnimationObserver.init();
    SmoothScroll.init();
    CardInteractions.init();
    ThemeManager.init();
    KeyboardShortcuts.init();
    
    // Page-specific initializations
    initPageSpecific();
    
    Performance.mark('init-end');
    Performance.measure('init-start', 'init-end');
    
    console.log('🏡 Gruha Alankara initialized successfully!');
});

// ==========================================
// Page-Specific Initialization
// ==========================================
function initPageSpecific() {
    const path = window.location.pathname;
    
    if (path.includes('/analyze')) {
        initAnalyzePage();
    } else if (path.includes('/design')) {
        initDesignPage();
    } else if (path.includes('/catalog')) {
        initCatalogPage();
    } else {
        initHomePage();
    }
}

function initHomePage() {
    // Add parallax effect to hero section
    window.addEventListener('scroll', Utils.debounce(() => {
        const scrolled = window.pageYOffset;
        const hero = document.querySelector('.hero-content');
        if (hero) {
            hero.style.transform = `translateY(${scrolled * 0.5}px)`;
            hero.style.opacity = 1 - (scrolled / 500);
        }
    }, 10));
}

function initAnalyzePage() {
    console.log('Analyze page initialized');
    // File upload handler is initialized in analyze.html
}

function initDesignPage() {
    console.log('Design page initialized');
    // Design page specific code is in design.html
}

function initCatalogPage() {
    console.log('Catalog page initialized');
    // Catalog filtering and sorting logic
    setupCatalogFilters();
}

function openLiveAR() {
    window.location.href = "{{ url_for('live_ar_camera') }}";
}


function setupCatalogFilters() {
    const styleFilter = document.getElementById('styleFilter');
    const roomFilter = document.getElementById('roomFilter');
    const sortBy = document.getElementById('sortBy');
    
    if (styleFilter) {
        styleFilter.addEventListener('change', filterCatalog);
    }
    
    if (roomFilter) {
        roomFilter.addEventListener('change', filterCatalog);
    }
    
    if (sortBy) {
        sortBy.addEventListener('change', sortCatalog);
    }
}

function filterCatalog() {
    const styleFilter = document.getElementById('styleFilter');
    const roomFilter = document.getElementById('roomFilter');
    const cards = document.querySelectorAll('.catalog-card');
    
    const selectedStyle = styleFilter ? styleFilter.value : '';
    const selectedRoom = roomFilter ? roomFilter.value : '';
    
    cards.forEach(card => {
        const cardStyle = card.getAttribute('data-style');
        const cardRoom = card.getAttribute('data-room');
        
        const styleMatch = !selectedStyle || cardStyle === selectedStyle;
        const roomMatch = !selectedRoom || cardRoom === selectedRoom;
        
        if (styleMatch && roomMatch) {
            card.style.display = 'block';
            setTimeout(() => {
                card.style.opacity = '1';
                card.style.transform = 'translateY(0)';
            }, 50);
        } else {
            card.style.opacity = '0';
            card.style.transform = 'translateY(20px)';
            setTimeout(() => {
                card.style.display = 'none';
            }, 300);
        }
    });
}

function sortCatalog() {
    const sortBy = document.getElementById('sortBy');
    if (!sortBy) return;
    
    const grid = document.querySelector('.catalog-grid');
    if (!grid) return;
    
    const cards = Array.from(grid.querySelectorAll('.catalog-card'));
    const sortValue = sortBy.value;
    
    cards.sort((a, b) => {
        switch(sortValue) {
            case 'date-desc':
                return new Date(b.querySelector('.card-date').textContent) - 
                       new Date(a.querySelector('.card-date').textContent);
            case 'date-asc':
                return new Date(a.querySelector('.card-date').textContent) - 
                       new Date(b.querySelector('.card-date').textContent);
            case 'budget-desc':
                return parseFloat(b.querySelector('.info-item:last-child span').textContent.replace('$', '')) -
                       parseFloat(a.querySelector('.info-item:last-child span').textContent.replace('$', ''));
            case 'budget-asc':
                return parseFloat(a.querySelector('.info-item:last-child span').textContent.replace('$', '')) -
                       parseFloat(b.querySelector('.info-item:last-child span').textContent.replace('$', ''));
            default:
                return 0;
        }
    });
    
    // Re-append sorted cards
    cards.forEach(card => grid.appendChild(card));
}

// ==========================================
// Export for use in other scripts
// ==========================================
window.GruhaAlankara = {
    AppState,
    Utils,
    Storage,
    FormValidation,
    ThemeManager,
    FileUploadHandler,
    Performance
};

console.log('🎨 Gruha Alankara JS loaded successfully!');
