// Main JavaScript for Airline Reservation System

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    initializeTooltips();
    
    // Initialize popovers
    initializePopovers();
    
    // Handle form validation
    setupFormValidation();
    
    // Handle delete confirmations
    setupDeleteConfirmations();
    
    // Handle search functionality
    setupSearch();
    
    // Handle date pickers
    setupDatePickers();
    
    // Auto-dismiss alerts
    setupAlerts();
});

// Initialize Bootstrap Tooltips
function initializeTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// Initialize Bootstrap Popovers
function initializePopovers() {
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function(popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
}

// Form Validation
function setupFormValidation() {
    const forms = document.querySelectorAll('.needs-validation');
    
    Array.from(forms).forEach(function(form) {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        }, false);
    });
}

// Delete Confirmations
function setupDeleteConfirmations() {
    const deleteButtons = document.querySelectorAll('.delete-confirm');
    
    deleteButtons.forEach(function(button) {
        button.addEventListener('click', function(e) {
            const itemName = this.getAttribute('data-item-name') || 'item';
            if (!confirm(`Are you sure you want to delete ${itemName}? This action cannot be undone.`)) {
                e.preventDefault();
            }
        });
    });
}

// Search Functionality
function setupSearch() {
    const searchInput = document.getElementById('searchInput');
    const searchResults = document.getElementById('searchResults');
    
    if (searchInput) {
        searchInput.addEventListener('keyup', function(e) {
            const query = this.value.toLowerCase();
            const items = document.querySelectorAll('.search-item');
            
            items.forEach(function(item) {
                const text = item.textContent.toLowerCase();
                if (text.includes(query)) {
                    item.style.display = '';
                } else {
                    item.style.display = 'none';
                }
            });
        });
    }
}

// Date Pickers
function setupDatePickers() {
    const dateInputs = document.querySelectorAll('input[type="date"]');
    
    dateInputs.forEach(function(input) {
        // Set min date to today
        if (input.id === 'date' || input.id === 'departure_date') {
            const today = new Date().toISOString().split('T')[0];
            input.setAttribute('min', today);
        }
    });
}

// Auto-dismiss Alerts
function setupAlerts() {
    const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const closeButton = alert.querySelector('.btn-close');
            if (closeButton) {
                closeButton.click();
            }
        }, 5000);
    });
}

// Format Currency
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

// Format Date
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

// Get Status Badge Class
function getStatusBadgeClass(status) {
    const statusMap = {
        'confirmed': 'badge-success',
        'cancelled': 'badge-danger',
        'pending': 'badge-warning',
        'completed': 'badge-info'
    };
    return statusMap[status] || 'badge-secondary';
}

// Calculate Total Price
function calculateTotalPrice(price, seats) {
    return price * seats;
}

// Validate Email
function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

// Validate Phone Number
function validatePhone(phone) {
    const re = /^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$/;
    return re.test(phone);
}

// Show Loading Spinner
function showLoading(buttonId) {
    const button = document.getElementById(buttonId);
    if (button) {
        button.disabled = true;
        button.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Loading...';
    }
}

// Hide Loading Spinner
function hideLoading(buttonId, originalText) {
    const button = document.getElementById(buttonId);
    if (button) {
        button.disabled = false;
        button.innerHTML = originalText;
    }
}

// Print Booking Details
function printBooking(bookingId) {
    const printContent = document.getElementById(`booking-${bookingId}`);
    if (printContent) {
        const originalContent = document.body.innerHTML;
        document.body.innerHTML = printContent.innerHTML;
        window.print();
        document.body.innerHTML = originalContent;
        location.reload();
    }
}

// Export to CSV
function exportToCSV(tableId, filename) {
    const table = document.getElementById(tableId);
    if (!table) return;
    
    let csv = [];
    const rows = table.querySelectorAll('tr');
    
    rows.forEach(function(row) {
        const rowData = [];
        const cells = row.querySelectorAll('td, th');
        cells.forEach(function(cell) {
            rowData.push(cell.textContent.trim());
        });
        csv.push(rowData.join(','));
    });
    
    const csvContent = csv.join('\n');
    const blob = new Blob([csvContent], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename || 'data.csv';
    a.click();
    window.URL.revokeObjectURL(url);
}

// Filter Table
function filterTable(inputId, tableId) {
    const input = document.getElementById(inputId);
    const table = document.getElementById(tableId);
    
    if (input && table) {
        input.addEventListener('keyup', function() {
            const filter = this.value.toLowerCase();
            const rows = table.querySelectorAll('tbody tr');
            
            rows.forEach(function(row) {
                const text = row.textContent.toLowerCase();
                row.style.display = text.includes(filter) ? '' : 'none';
            });
        });
    }
}

// Toggle Password Visibility
function togglePasswordVisibility(inputId, toggleId) {
    const input = document.getElementById(inputId);
    const toggle = document.getElementById(toggleId);
    
    if (input && toggle) {
        toggle.addEventListener('click', function() {
            const type = input.getAttribute('type') === 'password' ? 'text' : 'password';
            input.setAttribute('type', type);
            this.classList.toggle('fa-eye');
            this.classList.toggle('fa-eye-slash');
        });
    }
}

// Auto-complete Airport Codes
const airportCodes = {
    'JFK': 'John F. Kennedy International Airport',
    'LAX': 'Los Angeles International Airport',
    'LHR': 'London Heathrow Airport',
    'CDG': 'Charles de Gaulle Airport',
    'DXB': 'Dubai International Airport',
    'HND': 'Tokyo Haneda Airport',
    'ORD': 'O\'Hare International Airport',
    'FRA': 'Frankfurt Airport',
    'AMS': 'Amsterdam Airport Schiphol',
    'SYD': 'Sydney Kingsford Smith Airport'
};

function suggestAirport(inputId, suggestionsId) {
    const input = document.getElementById(inputId);
    const suggestions = document.getElementById(suggestionsId);
    
    if (input && suggestions) {
        input.addEventListener('input', function() {
            const value = this.value.toUpperCase();
            suggestions.innerHTML = '';
            
            if (value.length > 0) {
                const matches = Object.keys(airportCodes).filter(code => 
                    code.includes(value) || airportCodes[code].toLowerCase().includes(value.toLowerCase())
                );
                
                if (matches.length > 0) {
                    suggestions.style.display = 'block';
                    matches.forEach(function(match) {
                        const div = document.createElement('div');
                        div.className = 'suggestion-item';
                        div.innerHTML = `<strong>${match}</strong> - ${airportCodes[match]}`;
                        div.addEventListener('click', function() {
                            input.value = match;
                            suggestions.style.display = 'none';
                        });
                        suggestions.appendChild(div);
                    });
                } else {
                    suggestions.style.display = 'none';
                }
            } else {
                suggestions.style.display = 'none';
            }
        });
        
        document.addEventListener('click', function(e) {
            if (!suggestions.contains(e.target) && e.target !== input) {
                suggestions.style.display = 'none';
            }
        });
    }
}

// Initialize all features when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    // Initialize search
    setupSearch();
    
    // Initialize date pickers
    setupDatePickers();
    
    // Initialize auto-suggest for airport codes
    if (document.getElementById('origin-code')) {
        suggestAirport('origin-code', 'origin-suggestions');
    }
    if (document.getElementById('destination-code')) {
        suggestAirport('destination-code', 'destination-suggestions');
    }
    
    // Initialize password toggles
    if (document.getElementById('id_password')) {
        togglePasswordVisibility('id_password', 'toggle-password');
    }
    if (document.getElementById('id_password1')) {
        togglePasswordVisibility('id_password1', 'toggle-password1');
    }
    if (document.getElementById('id_password2')) {
        togglePasswordVisibility('id_password2', 'toggle-password2');
    }
    
    // Initialize table filters
    if (document.getElementById('filterInput') && document.getElementById('dataTable')) {
        filterTable('filterInput', 'dataTable');
    }
});