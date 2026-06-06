'use client';
import React, { useState } from 'react';
import { apiClient } from '../app/lib/api';

const Register: React.FC = () => {
    const [email, setEmail] = useState('');
    const [fullName, setFullName] = useState('');
    const [password, setPassword] = useState('');

    const handleRegister = async (e: React.FormEvent) => {
        e.preventDefault();
        try {
            await apiClient('/api/v1/auth/register', {
                method: 'POST',
                body: JSON.stringify({ email, full_name: fullName, password }),
                headers: { 'Content-Type': 'application/json' }
            });
            alert("Đăng ký thành công!");
            window.location.href = '/login'; // Chuyển về trang đăng nhập
        } catch (error: any) {
            alert("Đăng ký thất bại: " + error.message);
        }
    };

    return (
        <form onSubmit={handleRegister} className="p-6 border rounded shadow-lg w-80 bg-white">
            <h2 className="text-xl font-bold mb-4">Tạo tài khoản</h2>
            <input className="w-full border p-2 mb-2" type="email" placeholder="Email" value={email} onChange={e => setEmail(e.target.value)} required />
            <input className="w-full border p-2 mb-2" type="text" placeholder="Họ và tên" value={fullName} onChange={e => setFullName(e.target.value)} required />
            <input className="w-full border p-2 mb-4" type="password" placeholder="Mật khẩu" value={password} onChange={e => setPassword(e.target.value)} required />
            <button className="w-full bg-blue-600 text-white p-2 rounded hover:bg-blue-700">Đăng ký</button>
            <p className="mt-4 text-sm text-center">Đã có tài khoản? <a href="/login" className="text-blue-500 underline">Đăng nhập</a></p>
        </form>
    );
};
export default Register;