"use client";

import { useEffect, useState } from "react";
import { MapContainer, Marker, TileLayer, useMapEvents, useMap, Popup } from "react-leaflet";
import L from "leaflet";
import "leaflet/dist/leaflet.css";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "";
const centerPosition: [number, number] = [16.068, 108.221];

const placeIcon = L.divIcon({ className: "price-pin price-pin--place", html: "<span></span>", iconSize: [28, 28], iconAnchor: [14, 28] });
const draftIcon = L.divIcon({ className: "price-pin price-pin--draft", html: "<span></span>", iconSize: [28, 28], iconAnchor: [14, 28] });

function MapAutoFly({ position }: { position: [number, number] | null }) {
  const map = useMap();
  useEffect(() => { if (position) map.flyTo(position, 16); }, [position, map]);
  return null;
}

function MapResizeTrigger({ isMapExpanded }: { isMapExpanded: boolean }) {
  const map = useMap();
  useEffect(() => { map.invalidateSize(); }, [isMapExpanded, map]);
  return null;
}

function MapClickHandler({ onPick }: { onPick: (pos: [number, number]) => void }) {
  useMapEvents({ click(e) { onPick([e.latlng.lat, e.latlng.lng]); } });
  return null;
}

export default function MapComponent() {
  const [locations, setLocations] = useState<any[]>([]);
  const [likes, setLikes] = useState<Record<number, number>>({});
  const [dislikes, setDislikes] = useState<Record<number, number>>({});
  const [clickedPosition, setClickedPosition] = useState<[number, number] | null>(null);
  const [imageFile, setImageFile] = useState<File | null>(null);
  const [formData, setFormData] = useState({ name: "", address: "", item_name: "", price: "", caption: "" });
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isMapExpanded, setIsMapExpanded] = useState(false);

  const fetchLocations = async () => {
    try {
      const res = await fetch(`${API_BASE_URL}/api/v1/locations`);
      const data = await res.json();
      setLocations(data);
    } catch { console.error("Lỗi tải danh sách"); }
  };

  useEffect(() => { void fetchLocations(); }, []);

  const imageUrl = (path?: string) => (!path ? "" : path.startsWith("http") ? path : `${API_BASE_URL}${path}`);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (isSubmitting) return;
    setIsSubmitting(true);
    try {
      let finalPosition = clickedPosition;
      if (!finalPosition) {
        finalPosition = await new Promise((resolve) => {
          navigator.geolocation.getCurrentPosition((pos) => resolve([pos.coords.latitude, pos.coords.longitude]), () => resolve(null));
        });
      }
      if (!finalPosition) { alert("Vui lòng chọn vị trí!"); setIsSubmitting(false); return; }

      const form = new FormData();
      if (imageFile) form.append("file", imageFile);
      const imgRes = await fetch(`${API_BASE_URL}/api/v1/upload-image`, { method: "POST", body: form });
      const imgData = await imgRes.json();

      const payload = {
        name: formData.name, street_address: formData.address,
        latitude: finalPosition[0], longitude: finalPosition[1],
        prices: [{ item_name: formData.item_name, price: Number(formData.price), bill_image: imgData.url, caption: formData.caption }]
      };
      
      const res = await fetch(`${API_BASE_URL}/api/v1/locations`, {
        method: "POST",
        headers: { "Content-Type": "application/json", Authorization: `Bearer ${localStorage.getItem("access_token")}` },
        body: JSON.stringify(payload),
      });
      if (res.ok) {
        setFormData({ name: "", address: "", item_name: "", price: "", caption: "" });
        setImageFile(null); setClickedPosition(null);
        await fetchLocations();
      }
    } finally { setIsSubmitting(false); }
  };

  return (
    <section className={`workspace ${isMapExpanded ? "workspace--map-expanded" : "workspace--feed-focused"}`}>
      <aside className="social-panel">
        <form className="composer" onSubmit={handleSubmit}>
          <h2>Đăng giá mới</h2>
          <input required placeholder="Tên quán..." value={formData.name} onChange={(e) => setFormData({...formData, name: e.target.value})} />
          <input required placeholder="Địa chỉ..." value={formData.address} onChange={(e) => setFormData({...formData, address: e.target.value})} />
          <div className="field-grid">
            <input required placeholder="Món ăn..." value={formData.item_name} onChange={(e) => setFormData({...formData, item_name: e.target.value})} />
            <input required type="number" placeholder="Giá..." value={formData.price} onChange={(e) => setFormData({...formData, price: e.target.value})} />
          </div>
          <textarea placeholder="Ghi chú thêm..." value={formData.caption} onChange={(e) => setFormData({...formData, caption: e.target.value})} />
          <label className="image-uploader">
            <input type="file" accept="image/*" onChange={(e) => setImageFile(e.target.files?.[0] ?? null)} />
            {imageFile ? <img src={URL.createObjectURL(imageFile)} alt="preview" /> : <span>📸 Chọn ảnh hóa đơn</span>}
          </label>
          <button type="submit" disabled={isSubmitting}>{isSubmitting ? "Đang xử lý..." : "Đăng bài"}</button>
        </form>

<div className="feed-list">
  {locations.map((loc) => {
    // Debug: Bác mở F12 -> Console xem nó in ra gì để biết caption nằm đâu
    console.log("Dữ liệu một địa điểm:", loc); 
    
    return (
      <div key={loc.id} className="feed-card">
        {loc.prices?.[0]?.bill_image ? (
          <img src={imageUrl(loc.prices[0].bill_image)} alt={loc.name} />
        ) : (
          <div className="feed-card__placeholder">No Img</div>
        )}
        
        <div className="feed-card__body">
          <strong>{loc.name}</strong>
          <p>{loc.street_address}</p>
          
          {/* CÁCH HIỂN THỊ GHI CHÚ */}
          {loc.prices?.[0]?.caption ? (
            <p style={{ fontStyle: 'italic', fontSize: '12px', color: '#666', margin: '5px 0' }}>
              Ghi chú: "{loc.prices[0].caption}"
            </p>
          ) : (
             // Trường hợp caption nằm ở cấp độ khác (bác kiểm tra Console nhé)
             loc.caption && <p style={{ fontStyle: 'italic', fontSize: '12px', color: '#666' }}>"{loc.caption}"</p>
          )}

          <div className="card-actions">
            <button onClick={() => setLikes(p => ({...p, [loc.id]: (p[loc.id]||0) + 1}))}>👍 {likes[loc.id] || 0}</button>
            <button onClick={() => setDislikes(p => ({...p, [loc.id]: (p[loc.id]||0) + 1}))}>👎 {dislikes[loc.id] || 0}</button>
          </div>
        </div>
      </div>
    );
  })}
</div>
      </aside>

      <div className="map-stage">
        <button className="map-toggle-expand-btn" onClick={() => setIsMapExpanded(!isMapExpanded)}>{isMapExpanded ? "✕ Thu nhỏ" : "⛶ Bản đồ lớn"}</button>
        <MapContainer center={centerPosition} zoom={13} className="leaflet-map">
          <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
          <MapResizeTrigger isMapExpanded={isMapExpanded} />
          <MapClickHandler onPick={setClickedPosition} />
          <MapAutoFly position={clickedPosition} />
          {locations.map((loc) => (
             <Marker key={loc.id} position={[Number(loc.latitude), Number(loc.longitude)]} icon={placeIcon}>
                <Popup>
                    <div className="map-popup">
                        {loc.prices?.[0]?.bill_image && <img src={imageUrl(loc.prices[0].bill_image)} alt={loc.name} style={{width:'100%', height:'100px', objectFit:'cover'}} />}
                        <h3>{loc.name}</h3>
                        <p>{loc.street_address}</p>
                        {loc.prices?.[0]?.caption && <p><em>{loc.prices[0].caption}</em></p>}
                        <strong>{Number(loc.prices?.[0]?.price || 0).toLocaleString()}đ</strong>
                    </div>
                </Popup>
             </Marker>
          ))}
          {clickedPosition && <Marker position={clickedPosition} icon={draftIcon} />}
        </MapContainer>
      </div>
    </section>
  );
}