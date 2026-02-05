/**
 * Document Converter Suite - JavaScript
 * Handles file upload, drag & drop, conversion, and download
 */

let selectedFile = null;
let selectedFormat = null;
let downloadUrl = null;

// DOM Elements
const dropZone = document.getElementById('dropZone');
const fileInput = document.getElementById('fileInput');
const uploadContent = document.getElementById('uploadContent');
const fileInfo = document.getElementById('fileInfo');
const conversionOptions = document.getElementById('conversionOptions');
const formatsList = document.getElementById('formatsList');
const progressContainer = document.getElementById('progressContainer');
const progressBar = document.getElementById('progressBar');
const progressText = document.getElementById('progressText');
const progressPercent = document.getElementById('progressPercent');
const downloadContainer = document.getElementById('downloadContainer');
const downloadBtn = document.getElementById('downloadBtn');

// File type icons mapping
const fileIcons = {
    'pdf': 'fas fa-file-pdf',
    'docx': 'fas fa-file-word',
    'doc': 'fas fa-file-word',
    'txt': 'fas fa-file-alt',
    'xlsx': 'fas fa-file-excel',
    'xls': 'fas fa-file-excel',
    'csv': 'fas fa-file-csv',
    'json': 'fas fa-file-code',
    'png': 'fas fa-file-image',
    'jpg': 'fas fa-file-image',
    'jpeg': 'fas fa-file-image',
    'webp': 'fas fa-file-image',
    'heic': 'fas fa-file-image',
    'bmp': 'fas fa-file-image',
    'gif': 'fas fa-file-image',
    'tiff': 'fas fa-file-image'
};

// Format display names
// Format display names
const formatNames = {
    'pdf': 'PDF',
    'docx': window.i18n?.['word'] || 'Word',
    'doc': window.i18n?.['word'] || 'Word',
    'txt': window.i18n?.['text'] || 'Text',
    'xlsx': window.i18n?.['excel'] || 'Excel',
    'xls': window.i18n?.['excel'] || 'Excel',
    'csv': 'CSV',
    'json': 'JSON',
    'png': 'PNG',
    'jpg': 'JPG',
    'jpeg': 'JPG',
    'webp': 'WebP',
    'images': window.i18n?.['images'] || 'Images'
};

// Drag and drop events
dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('dragover');
});

dropZone.addEventListener('dragleave', () => {
    dropZone.classList.remove('dragover');
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('dragover');

    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleFileSelect(files[0]);
    }
});

// File input change
fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        handleFileSelect(e.target.files[0]);
    }
});

// Handle file selection
async function handleFileSelect(file) {
    selectedFile = file;

    // Display file info
    const fileName = file.name;
    const fileSize = formatFileSize(file.size);
    const fileExt = fileName.split('.').pop().toLowerCase();

    document.getElementById('fileName').textContent = fileName;
    document.getElementById('fileSize').textContent = fileSize;
    document.getElementById('fileIcon').className = `file-icon ${fileIcons[fileExt] || 'fas fa-file'}`;

    uploadContent.classList.add('hidden');
    fileInfo.classList.remove('hidden');

    // Fetch available conversions
    try {
        const response = await fetch(`/api/available-conversions/${fileExt}`);
        const data = await response.json();

        if (data.success && data.conversions.length > 0) {
            displayConversionOptions(data.conversions);
        } else {
            showNotification('error', window.i18n?.['no_conversions'] || 'No conversions available');
        }
    } catch (error) {
        showNotification('error', window.i18n?.['error_server'] || 'Server error');
    }
}

// Display conversion options
function displayConversionOptions(formats) {
    formatsList.innerHTML = '';

    formats.forEach(format => {
        const btn = document.createElement('button');
        btn.className = 'format-badge rounded-xl p-4 text-white font-semibold hover:shadow-lg transition-all';
        btn.innerHTML = `
            <i class="${fileIcons[format] || 'fas fa-file'} text-2xl mb-2"></i>
            <p>${formatNames[format] || format.toUpperCase()}</p>
        `;
        btn.onclick = () => selectFormat(format);
        formatsList.appendChild(btn);
    });

    conversionOptions.classList.remove('hidden');
}

// Select conversion format
function selectFormat(format) {
    selectedFormat = format;

    // Highlight selected format
    const badges = formatsList.querySelectorAll('button');
    badges.forEach(badge => {
        badge.classList.remove('ring-4', 'ring-white');
    });
    event.currentTarget.classList.add('ring-4', 'ring-white');

    // Start conversion
    convertFile();
}

// Convert file
async function convertFile() {
    if (!selectedFile || !selectedFormat) return;

    // Show progress
    conversionOptions.classList.add('hidden');
    progressContainer.classList.remove('hidden');

    // Simulate progress (since we don't have real progress tracking)
    animateProgress();

    // Create form data
    const formData = new FormData();
    formData.append('file', selectedFile);
    formData.append('target_format', selectedFormat);

    try {
        const response = await fetch('/api/upload', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.success) {
            downloadUrl = data.download_url;
            showSuccess();
        } else {
            showNotification('error', data.error || window.i18n?.['conversion_failed'] || 'Conversion failed');
            resetProgress();
        }
    } catch (error) {
        showNotification('error', window.i18n?.['error_server'] || 'Server error');
        resetProgress();
    }
}

// Animate progress bar
function animateProgress() {
    let progress = 0;
    const interval = setInterval(() => {
        if (progress >= 90) {
            clearInterval(interval);
            return;
        }
        progress += Math.random() * 15;
        if (progress > 90) progress = 90;

        progressBar.style.width = progress + '%';
        progressPercent.textContent = Math.round(progress) + '%';
    }, 200);
}

// Show success and download button
function showSuccess() {
    progressBar.style.width = '100%';
    progressPercent.textContent = '100%';
    progressText.textContent = window.i18n?.['conversion_complete'] || 'Conversion Complete!';

    setTimeout(() => {
        progressContainer.classList.add('hidden');
        downloadContainer.classList.remove('hidden');
        showNotification('success', window.i18n?.['conversion_success'] || 'Conversion successful!');
    }, 500);
}

// Download file
downloadBtn.addEventListener('click', () => {
    if (downloadUrl) {
        window.location.href = downloadUrl;
    }
});

// Reset app
function resetApp() {
    selectedFile = null;
    selectedFormat = null;
    downloadUrl = null;

    fileInput.value = '';
    uploadContent.classList.remove('hidden');
    fileInfo.classList.add('hidden');
    conversionOptions.classList.add('hidden');
    progressContainer.classList.add('hidden');
    downloadContainer.classList.add('hidden');

    progressBar.style.width = '0%';
    progressPercent.textContent = '0%';
    progressText.textContent = window.i18n?.['converting'] || 'Converting...';
}

// Reset progress
function resetProgress() {
    progressContainer.classList.add('hidden');
    conversionOptions.classList.remove('hidden');
    progressBar.style.width = '0%';
    progressPercent.textContent = '0%';
}

// Show notification
function showNotification(type, message) {
    const notification = document.getElementById('notification');

    const bgColor = type === 'success' ? 'bg-green-500' : 'bg-red-500';
    const icon = type === 'success' ? 'fas fa-check-circle' : 'fas fa-exclamation-circle';

    notification.className = `notification ${bgColor} text-white px-6 py-4 rounded-lg shadow-xl`;
    notification.innerHTML = `
        <div class="flex items-center gap-3">
            <i class="${icon} text-2xl"></i>
            <span class="font-semibold">${message}</span>
        </div>
    `;

    notification.classList.add('show');

    setTimeout(() => {
        notification.classList.remove('show');
    }, 3000);
}

// Format file size
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}
