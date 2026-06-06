"use client"; // Đảm bảo trang này cũng là client component
import dynamic from 'next/dynamic';
import Header from '../components/Header';
import Footer from '../components/Footer';

// Tải MapComponent mà không dùng Server Side Rendering (SSR)
const MapComponent = dynamic(() => import('../components/MapComponent'), { 
  ssr: false,
  loading: () => <p>Đang tải bản đồ...</p> 
});

export default function HomePage() {
  return (
    <main className="app-shell">
      <Header status="Đang tải..." />
      <MapComponent />
      <Footer />
    </main>
  );
}