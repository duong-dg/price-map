'use client';
import React, { useEffect, useState } from 'react';

export default function Header({ status }: { status: string }) {
  const [isLoggedIn, setIsLoggedIn] = useState(false);

  useEffect(() => {
    // Kiểm tra token mỗi khi Header mount
    setIsLoggedIn(!!localStorage.getItem('access_token'));
  }, []);

  const handleLogout = () => {
    localStorage.removeItem('access_token');
    window.location.reload();
  };

  return (
    <header className="topbar">
      <div>
        <p className="eyebrow">Price Map Social</p>
        <h1>Cộng đồng giá thực tế</h1>
      </div>
      
      <div className="topbar__actions">
        <span className="status-dot" />
        <span>{status}</span>
        
        {isLoggedIn ? (
          <button type="button" className="logout-button" onClick={handleLogout}>
            Đăng xuất
          </button>
        ) : (
          <div style={{ display: 'flex', gap: '10px' }}>
            <button type="button" className="login-button" onClick={() => window.location.href = '/login'}>
              Đăng nhập
            </button>
            <button type="button" className="register-button" onClick={() => window.location.href = '/register'}>
              Đăng ký
            </button>
          </div>
        )}
      </div>
    </header>
  );
}