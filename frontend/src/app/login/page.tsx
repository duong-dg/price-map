'use client'; // Bắt buộc để dùng các component client
import Login from '../../components/Login'; // Trỏ đúng đường dẫn tới file Login.tsx của bác

export default function LoginPage() {
  return (
    <div style={{ padding: '50px', display: 'flex', justifyContent: 'center' }}>
      <Login />
    </div>
  );
}