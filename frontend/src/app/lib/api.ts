// src/lib/api.ts

// Không cần dùng process.env.NEXT_PUBLIC_API_URL nữa vì đã có Proxy
export const apiClient = async (endpoint: string, options: RequestInit = {}) => {
    // Vì đã có proxy, ta gọi thẳng đường dẫn bắt đầu bằng /api/v1/...
    const url = endpoint; 

    // Lấy token từ trình duyệt
    const token = typeof window !== 'undefined' ? localStorage.getItem('access_token') : null;

    const headers = {
        'Content-Type': 'application/json',
        ...(token ? { 'Authorization': `Bearer ${token}` } : {}),
        ...options.headers,
    };

    const response = await fetch(url, { ...options, headers });
    
    // Xử lý lỗi trả về từ Backend
    if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || `Lỗi ${response.status}: ${response.statusText}`);
    }
    
    return response.json();
};