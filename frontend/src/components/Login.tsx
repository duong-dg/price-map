// src/components/Login.tsx
'use client'; // BẮT BUỘC có dòng này vì dùng useState và localStorage
import React, { useState } from 'react';
import { apiClient } from '../app/lib/api'; // Dùng hàm apiClient đã cấu hình Proxy

const Login: React.FC = () => {
    const [email, setEmail] = useState<string>('');
    const [password, setPassword] = useState<string>('');

    const handleLogin = async (e: React.FormEvent) => {
        e.preventDefault();
        
        // FastAPI Login thường yêu cầu x-www-form-urlencoded
        const formData = new URLSearchParams();
        formData.append('username', email);
        formData.append('password', password);

        try {
            // Gọi qua Proxy bằng đường dẫn tương đối
            const data = await apiClient('/api/v1/auth/login', {
                method: 'POST',
                body: formData,
                headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
            });
            
            localStorage.setItem('access_token', data.access_token);
            alert("Đăng nhập thành công!");
            window.location.reload(); 
        } catch (error) {
            alert("Sai email hoặc mật khẩu!");
        }
    };

    return (
        <form onSubmit={handleLogin} className="p-4 border rounded shadow-md w-80 mx-auto">
            {/* Giao diện giữ nguyên */}
            <h2 className="text-xl font-bold mb-4">Đăng nhập</h2>
            <input 
                className="w-full border p-2 mb-2" 
                type="email" 
                placeholder="Email" 
                value={email} 
                onChange={(e) => setEmail(e.target.value)} 
            />
            <input 
                className="w-full border p-2 mb-4" 
                type="password" 
                placeholder="Mật khẩu" 
                value={password} 
                onChange={(e) => setPassword(e.target.value)} 
            />
            <button className="w-full bg-green-500 text-white p-2 rounded">Đăng nhập</button>
        </form>
    );
};

export default Login;