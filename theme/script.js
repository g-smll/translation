// Global variables
let selectedFiles = [];
let translationInProgress = false;
let fileProcessing = false;

// AI模型描述
const modelDescriptions = {
    'qwen3-30b': '高性能多语言模型，翻译质量卓越',
    'deepseek-v3': '先进推理模型，多语言能力强劲',
    'gpt5': '最新GPT模型，翻译准确度和上下文理解能力超群'
};

// 语言名称映射
const languageNames = {
    'auto': '自动检测',
    'en': '英语',
    'zh': '中文（简体）',
    'zh-tw': '中文（繁体）',
    'ja': '日语',
    'ko': '韩语',
    'es': '西班牙语',
    'fr': '法语',
    'de': '德语',
    'it': '意大利语',
    'pt': '葡萄牙语',
    'ru': '俄语',
    'ar': '阿拉伯语',
    'hi': '印地语',
    'th': '泰语',
    'vi': '越南语',
    'tr': '土耳其语',
    'pl': '波兰语',
    'nl': '荷兰语',
    'sv': '瑞典语',
    'da': '丹麦语',
    'no': '挪威语',
    'fi': '芬兰语',
    'cs': '捷克语',
    'sk': '斯洛伐克语',
    'hu': '匈牙利语',
    'ro': '罗马尼亚语',
    'bg': '保加利亚语',
    'hr': '克罗地亚语',
    'sl': '斯洛文尼亚语',
    'et': '爱沙尼亚语',
    'lv': '拉脱维亚语',
    'lt': '立陶宛语',
    'mt': '马耳他语',
    'ga': '爱尔兰语',
    'cy': '威尔士语',
    'is': '冰岛语'
};

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    initializeEventListeners();
    updateTranslateButton();
    updateModelDescription();
});

// Initialize all event listeners
function initializeEventListeners() {
    // File upload events
    const uploadArea = document.getElementById('uploadArea');
    const fileInput = document.getElementById('fileInput');
    const uploadBtn = document.getElementById('uploadBtn');
    
    // Only add click event to the upload button, not the entire area
    uploadBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        fileInput.click();
    });
    
    // Add click event to upload area but exclude the button
    uploadArea.addEventListener('click', (e) => {
        // Don't trigger if click is on the button
        if (e.target.closest('.upload-btn')) {
            return;
        }
        fileInput.click();
    });
    
    uploadArea.addEventListener('dragover', handleDragOver);
    uploadArea.addEventListener('dragleave', handleDragLeave);
    uploadArea.addEventListener('drop', handleDrop);
    
    fileInput.addEventListener('change', handleFileSelect);
    
    // Language swap button
    document.getElementById('swapLanguages').addEventListener('click', swapLanguages);
    
    // Model selection change
    document.getElementById('aiModel').addEventListener('change', updateModelDescription);
    
    // Translation button
    document.getElementById('translateBtn').addEventListener('click', startTranslation);
    
    // Tab switching - Remove since we now use side-by-side layout
    // const tabButtons = document.querySelectorAll('.tab-btn');
    // tabButtons.forEach(button => {
    //     button.addEventListener('click', () => switchTab(button.dataset.tab));
    // });
    
    // File input change to update translate button state
    document.getElementById('sourceLanguage').addEventListener('change', updateTranslateButton);
    document.getElementById('targetLanguage').addEventListener('change', updateTranslateButton);
}

// File drag and drop handlers
function handleDragOver(e) {
    e.preventDefault();
    e.currentTarget.classList.add('dragover');
}

function handleDragLeave(e) {
    e.preventDefault();
    e.currentTarget.classList.remove('dragover');
}

function handleDrop(e) {
    e.preventDefault();
    e.currentTarget.classList.remove('dragover');
    
    const files = Array.from(e.dataTransfer.files);
    processFiles(files);
}

function handleFileSelect(e) {
    const files = Array.from(e.target.files);
    
    // Prevent processing if no files are selected
    if (files.length === 0) {
        return;
    }
    
    processFiles(files);
    
    // Clear the input value to allow selecting the same files again if needed
    e.target.value = '';
}

// Process selected files
function processFiles(files) {
    // Prevent multiple simultaneous processing
    if (fileProcessing) {
        return;
    }
    
    fileProcessing = true;
    
    const allowedTypes = ['.pdf', '.docx', '.pptx'];
    const validFiles = files.filter(file => {
        const extension = '.' + file.name.split('.').pop().toLowerCase();
        return allowedTypes.includes(extension);
    });
    
    if (validFiles.length === 0) {
        fileProcessing = false;
        showToast('请选择有效的文件类型（PDF、DOCX、PPTX）', 'error');
        return;
    }
    
    if (files.length !== validFiles.length) {
        showToast('部分文件已跳过，仅支持PDF、DOCX和PPTX文件。', 'warning');
    }
    
    selectedFiles = [...selectedFiles, ...validFiles];
    updateFileList();
    updateTranslateButton();
    
    showToast(`已成功添加 ${validFiles.length} 个文件`, 'success');
    
    // Reset processing flag
    fileProcessing = false;
}

// Update file list display
function updateFileList() {
    const fileList = document.getElementById('fileList');
    const filesContainer = document.getElementById('filesContainer');
    
    if (selectedFiles.length === 0) {
        fileList.style.display = 'none';
        return;
    }
    
    fileList.style.display = 'block';
    filesContainer.innerHTML = '';
    
    selectedFiles.forEach((file, index) => {
        const fileItem = createFileItem(file, index);
        filesContainer.appendChild(fileItem);
    });
}

// Create file item element
function createFileItem(file, index) {
    const fileItem = document.createElement('div');
    fileItem.className = 'file-item';
    
    const fileExtension = file.name.split('.').pop().toLowerCase();
    let iconClass = 'fas fa-file';
    
    switch (fileExtension) {
        case 'pdf': iconClass = 'fas fa-file-pdf'; break;
        case 'docx': iconClass = 'fas fa-file-word'; break;
        case 'pptx': iconClass = 'fas fa-file-powerpoint'; break;
    }
    
    fileItem.innerHTML = `
        <div class="file-info">
            <i class="${iconClass} file-icon"></i>
            <div class="file-details">
                <h5>${file.name}</h5>
                <span class="file-size">${formatFileSize(file.size)}</span>
            </div>
        </div>
        <button class="remove-file" onclick="removeFile(${index})">
            <i class="fas fa-times"></i>
        </button>
    `;
    
    return fileItem;
}

// Remove file from selection
function removeFile(index) {
    selectedFiles.splice(index, 1);
    updateFileList();
    updateTranslateButton();
    showToast('文件已移除', 'info');
}

// Format file size
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

// Swap source and target languages
function swapLanguages() {
    const sourceSelect = document.getElementById('sourceLanguage');
    const targetSelect = document.getElementById('targetLanguage');
    
    // 如果源语言是自动检测，则不能交换
    if (sourceSelect.value === 'auto') {
        showToast('源语言为自动检测时无法交换', 'warning');
        return;
    }
    
    const sourceValue = sourceSelect.value;
    const targetValue = targetSelect.value;
    
    sourceSelect.value = targetValue;
    targetSelect.value = sourceValue;
    
    showToast('语言已交换', 'success');
}

// Update model description
function updateModelDescription() {
    const modelSelect = document.getElementById('aiModel');
    const modelDescription = document.getElementById('modelDescription');
    
    modelDescription.textContent = modelDescriptions[modelSelect.value];
}

// Update translate button state
function updateTranslateButton() {
    const translateBtn = document.getElementById('translateBtn');
    const sourceLanguage = document.getElementById('sourceLanguage').value;
    const targetLanguage = document.getElementById('targetLanguage').value;
    
    const canTranslate = selectedFiles.length > 0 && 
                        sourceLanguage && 
                        targetLanguage && 
                        sourceLanguage !== targetLanguage &&
                        !translationInProgress;
    
    translateBtn.disabled = !canTranslate;
}

// Start translation process
async function startTranslation() {
    if (translationInProgress || selectedFiles.length === 0) return;
    
    const sourceLanguage = document.getElementById('sourceLanguage').value;
    const targetLanguage = document.getElementById('targetLanguage').value;
    const aiModel = document.getElementById('aiModel').value;
    
    if (sourceLanguage === targetLanguage) {
        showToast('源语言和目标语言不能相同', 'error');
        return;
    }
    
    translationInProgress = true;
    updateTranslateButton();
    
    // Show progress section
    const progressSection = document.getElementById('progressSection');
    progressSection.style.display = 'block';
    progressSection.scrollIntoView({ behavior: 'smooth' });
    
    try {
        await simulateTranslation();
        showTranslationResults();
        showToast('翻译成功完成！', 'success');
    } catch (error) {
        showToast('翻译失败，请重试。', 'error');
        console.error('Translation error:', error);
    } finally {
        translationInProgress = false;
        updateTranslateButton();
    }
}

// Simulate translation process
async function simulateTranslation() {
    const progressFill = document.getElementById('progressFill');
    const progressText = document.getElementById('progressText');
    
    const steps = [
        { progress: 10, text: '正在分析文档...' },
        { progress: 25, text: '正在提取文本内容...' },
        { progress: 40, text: '正在准备翻译模型...' },
        { progress: 60, text: '正在翻译内容...' },
        { progress: 80, text: '正在应用格式...' },
        { progress: 95, text: '正在完成文档...' },
        { progress: 100, text: '翻译完成！' }
    ];
    
    for (const step of steps) {
        await new Promise(resolve => setTimeout(resolve, 800 + Math.random() * 400));
        progressFill.style.width = step.progress + '%';
        progressText.textContent = step.text;
    }
    
    // Keep progress visible for a moment
    await new Promise(resolve => setTimeout(resolve, 1000));
}

// Show translation results - Updated for side-by-side layout
function showTranslationResults() {
    const previewSection = document.getElementById('previewSection');
    const originalContent = document.getElementById('originalContent');
    const translatedContent = document.getElementById('translatedContent');
    
    // Hide progress section
    document.getElementById('progressSection').style.display = 'none';
    
    // Show preview section
    previewSection.style.display = 'block';
    previewSection.scrollIntoView({ behavior: 'smooth' });
    
    // Generate mock content for demonstration
    generateMockContent(originalContent, translatedContent);
}

// Generate mock preview content
function generateMockContent(originalContainer, translatedContainer) {
    const sourceLanguage = document.getElementById('sourceLanguage').value;
    const targetLanguage = document.getElementById('targetLanguage').value;
    
    const sourceLangName = languageNames[sourceLanguage] || sourceLanguage;
    const targetLangName = languageNames[targetLanguage] || targetLanguage;
    
    // Original content
    originalContainer.innerHTML = `
        <div style="padding: 2rem; background: white; border-radius: 8px; border: 1px solid #e5e7eb;">
            <h3 style="color: #374151; margin-bottom: 1rem;">示例文档内容</h3>
            <p style="margin-bottom: 1rem; line-height: 1.6;">
                这是一个展示我们AI驱动翻译系统功能的示例文档。
                该文档包含各种类型的内容，包括标题、段落和格式化文本。
            </p>
            <h4 style="color: #4f46e5; margin: 1.5rem 0 1rem;">介绍</h4>
            <p style="margin-bottom: 1rem; line-height: 1.6;">
                我们的先进翻译系统支持多种文档格式，在保持原始格式的同时，
                提供35+种语言的准确翻译。
            </p>
            <ul style="margin: 1rem 0; padding-left: 2rem;">
                <li>高质量AI翻译</li>
                <li>格式保持</li>
                <li>多语言支持</li>
                <li>快速处理</li>
            </ul>
            <div style="margin-top: 2rem; padding: 1rem; background: #f3f4f6; border-radius: 6px;">
                <strong>语言:</strong> ${sourceLangName}<br>
                <strong>文档类型:</strong> ${selectedFiles[0]?.name.split('.').pop().toUpperCase() || 'PDF'}<br>
                <strong>页数:</strong> 1 / 1
            </div>
        </div>
    `;
    
    // Translated content (mock translation)
    translatedContainer.innerHTML = `
        <div style="padding: 2rem; background: white; border-radius: 8px; border: 1px solid #e5e7eb;">
            <h3 style="color: #374151; margin-bottom: 1rem;">翻译文档内容示例</h3>
            <p style="margin-bottom: 1rem; line-height: 1.6;">
                这是一个示例文档，展示了我们AI驱动系统的翻译能力。
                该文档包含各种类型的内容，包括标题、段落和格式化文本。
            </p>
            <h4 style="color: #4f46e5; margin: 1.5rem 0 1rem;">介绍</h4>
            <p style="margin-bottom: 1rem; line-height: 1.6;">
                我们的先进翻译系统支持多种文档格式，在保持原始格式的同时，
                提供35+种语言的准确翻译。
            </p>
            <ul style="margin: 1rem 0; padding-left: 2rem;">
                <li>高质量AI翻译</li>
                <li>格式保持</li>
                <li>多语言支持</li>
                <li>快速处理</li>
            </ul>
            <div style="margin-top: 2rem; padding: 1rem; background: #f3f4f6; border-radius: 6px;">
                <strong>语言:</strong> ${targetLangName}<br>
                <strong>文档类型:</strong> ${selectedFiles[0]?.name.split('.').pop().toUpperCase() || 'PDF'}<br>
                <strong>页数:</strong> 1 of 1
            </div>
        </div>
    `;
}

// Switch between preview tabs - No longer needed for side-by-side layout
// function switchTab(tabName) {
//     // Update tab buttons
//     document.querySelectorAll('.tab-btn').forEach(btn => {
//         btn.classList.remove('active');
//     });
//     document.querySelector(`[data-tab="${tabName}"]`).classList.add('active');
    
//     // Update panels
//     document.querySelectorAll('.preview-panel').forEach(panel => {
//         panel.classList.remove('active');
//     });
//     document.getElementById(`${tabName}Preview`).classList.add('active');
// }

// Download functions
function downloadOriginal() {
    if (selectedFiles.length === 0) {
        showToast('没有原始文件可供下载', 'warning');
        return;
    }
    
    showToast('正在下载原始文档...', 'info');
    
    // 在真实实现中，这里会触发实际的文件下载
    setTimeout(() => {
        showToast('原始文档下载完成', 'success');
    }, 1500);
}

function downloadTranslated() {
    if (selectedFiles.length === 0) {
        showToast('没有可用的翻译文件', 'warning');
        return;
    }
    
    showToast('正在准备翻译文档...', 'info');
    
    // 在真实实现中，这里会生成并下载翻译文件
    setTimeout(() => {
        showToast('翻译文档下载完成', 'success');
    }, 2000);
}

function shareDocument() {
    if (selectedFiles.length === 0) {
        showToast('没有可分享的文档', 'warning');
        return;
    }
    
    // 模拟分享功能
    const shareData = {
        title: '翻译文档',
        text: '查看这个翻译文档',
        url: window.location.href
    };
    
    if (navigator.share) {
        navigator.share(shareData)
            .then(() => showToast('文档分享成功', 'success'))
            .catch(() => showToast('分享已取消', 'info'));
    } else {
        // 备用方案 - 复制到剪贴板
        navigator.clipboard.writeText(shareData.url)
            .then(() => showToast('分享链接已复制到剪贴板', 'success'))
            .catch(() => showToast('无法复制分享链接', 'error'));
    }
}

// Toast notification system
function showToast(message, type = 'info') {
    const toastContainer = document.getElementById('toastContainer');
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    
    const icons = {
        success: 'fas fa-check-circle',
        error: 'fas fa-exclamation-circle',
        warning: 'fas fa-exclamation-triangle',
        info: 'fas fa-info-circle'
    };
    
    toast.innerHTML = `
        <i class="${icons[type]}" style="color: ${getToastColor(type)};"></i>
        <span>${message}</span>
    `;
    
    toastContainer.appendChild(toast);
    
    // Auto remove after 5 seconds
    setTimeout(() => {
        if (toast.parentNode) {
            toast.style.animation = 'slideOut 0.3s ease forwards';
            setTimeout(() => {
                toastContainer.removeChild(toast);
            }, 300);
        }
    }, 5000);
}

function getToastColor(type) {
    const colors = {
        success: '#10b981',
        error: '#ef4444',
        warning: '#f59e0b',
        info: '#3b82f6'
    };
    return colors[type] || colors.info;
}

// Add slideOut animation
const style = document.createElement('style');
style.textContent = `
    @keyframes slideOut {
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// Handle window resize for responsive design
window.addEventListener('resize', function() {
    // Adjust layout if needed
    if (window.innerWidth <= 768) {
        // Mobile adjustments
        document.querySelectorAll('.preview-actions').forEach(actions => {
            actions.style.flexDirection = 'column';
            actions.style.gap = '0.5rem';
        });
    } else {
        // Desktop adjustments
        document.querySelectorAll('.preview-actions').forEach(actions => {
            actions.style.flexDirection = 'row';
            actions.style.gap = '1rem';
        });
    }
});

// Initialize performance monitoring
function initPerformanceMonitoring() {
    if ('performance' in window) {
        window.addEventListener('load', function() {
            setTimeout(function() {
                const loadTime = performance.timing.loadEventEnd - performance.timing.navigationStart;
                console.log(`Page load time: ${loadTime}ms`);
            }, 0);
        });
    }
}

// Call performance monitoring
initPerformanceMonitoring();

// Export functions for global access
window.removeFile = removeFile;
window.downloadOriginal = downloadOriginal;
window.downloadTranslated = downloadTranslated;
window.shareDocument = shareDocument;