"use client";

import { useEffect, useMemo, useState } from "react";
import { MapContainer, Marker, Popup, TileLayer, useMapEvents } from "react-leaflet";
import L from "leaflet";
import "leaflet/dist/leaflet.css";

interface PriceReport {
  id?: number;
  item_name: string;
  price: number;
  bill_image?: string | null;
  likes?: number;
  dislikes?: number;
  created_at?: string;
}

interface LocationData {
  id: number;
  name: string;
  address?: string | null;
  latitude: number;
  longitude: number;
  created_at?: string;
  prices: PriceReport[];
}

type FormState = {
  name: string;
  address: string;
  item_name: string;
  price: string;
  caption: string;
};

const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://172.16.149.227:8000";

const centerPosition: [number, number] = [16.068, 108.221];

const placeIcon = L.divIcon({
  className: "price-pin price-pin--place",
  html: "<span></span>",
  iconSize: [34, 42],
  iconAnchor: [17, 38],
  popupAnchor: [0, -34],
});

const draftIcon = L.divIcon({
  className: "price-pin price-pin--draft",
  html: "<span></span>",
  iconSize: [38, 46],
  iconAnchor: [19, 42],
  popupAnchor: [0, -36],
});

function MapClickHandler({
  onPick,
}: {
  onPick: (position: [number, number]) => void;
}) {
  useMapEvents({
    click(event) {
      onPick([event.latlng.lat, event.latlng.lng]);
    },
  });

  return null;
}

function formatVnd(value: number) {
  return new Intl.NumberFormat("vi-VN", {
    style: "currency",
    currency: "VND",
    maximumFractionDigits: 0,
  }).format(value);
}

function imageUrl(path?: string | null) {
  if (!path) return "";
  if (path.startsWith("http")) return path;
  return `${API_BASE_URL}${path}`;
}

function newestPrice(location: LocationData) {
  return location.prices?.[location.prices.length - 1];
}

export default function MapComponent() {
  const [locations, setLocations] = useState<LocationData[]>([]);
  const [selectedLocationId, setSelectedLocationId] = useState<number | null>(null);
  const [clickedPosition, setClickedPosition] = useState<[number, number] | null>(null);
  const [imageFile, setImageFile] = useState<File | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [apiStatus, setApiStatus] = useState("Dang tai du lieu...");
  const [formData, setFormData] = useState<FormState>({
    name: "",
    address: "",
    item_name: "",
    price: "",
    caption: "",
  });

  const selectedLocation = useMemo(
    () => locations.find((location) => location.id === selectedLocationId),
    [locations, selectedLocationId],
  );

  const imagePreview = useMemo(
    () => (imageFile ? URL.createObjectURL(imageFile) : ""),
    [imageFile],
  );

  const totalReports = locations.reduce(
    (total, location) => total + (location.prices?.length ?? 0),
    0,
  );

  const fetchLocations = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/v1/locations`);
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const data = (await response.json()) as LocationData[];
      setLocations(data);
      setApiStatus(`${data.length} diem den dang duoc cong dong cap nhat`);
    } catch (error) {
      console.error("Loi ket noi API Backend:", error);
      setApiStatus("Chua ket noi duoc backend, map van san sang de chon vi tri");
    }
  };

  useEffect(() => {
    const timer = window.setTimeout(() => {
      void fetchLocations();
    }, 0);

    return () => window.clearTimeout(timer);
  }, []);

  useEffect(() => {
    return () => {
      if (imagePreview) URL.revokeObjectURL(imagePreview);
    };
  }, [imagePreview]);

  const handlePickPosition = (position: [number, number]) => {
    setClickedPosition(position);
    setSelectedLocationId(null);
  };

  const updateForm = (field: keyof FormState, value: string) => {
    setFormData((current) => ({ ...current, [field]: value }));
  };

  const uploadImage = async () => {
    if (!imageFile) return null;

    const payload = new FormData();
    payload.append("file", imageFile);

    const response = await fetch(`${API_BASE_URL}/api/v1/upload-image`, {
      method: "POST",
      body: payload,
    });

    if (!response.ok) {
      throw new Error("Upload image failed");
    }

    const data = (await response.json()) as { url: string };
    return data.url;
  };

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault();
    if (!clickedPosition || isSubmitting) return;

    setIsSubmitting(true);

    try {
      const uploadedImageUrl = await uploadImage();
      const payload = {
        name: formData.name.trim(),
        address: formData.address.trim(),
        latitude: clickedPosition[0],
        longitude: clickedPosition[1],
        prices: [
          {
            item_name: formData.item_name.trim(),
            price: Number.parseInt(formData.price, 10) || 0,
            bill_image: uploadedImageUrl,
          },
        ],
      };

      const response = await fetch(`${API_BASE_URL}/api/v1/locations`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (!response.ok) throw new Error(`HTTP ${response.status}`);

      setClickedPosition(null);
      setImageFile(null);
      setFormData({
        name: "",
        address: "",
        item_name: "",
        price: "",
        caption: "",
      });
      await fetchLocations();
      setApiStatus("Da dang bai va ghim len ban do");
    } catch (error) {
      console.error("Loi khi dang bai:", error);
      setApiStatus("Chua luu duoc bai dang, kiem tra backend/upload");
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <main className="app-shell">
      <header className="topbar">
        <div>
          <p className="eyebrow">Price Map Social</p>
          <h1>Cong dong gia thuc te</h1>
        </div>
        <div className="topbar__actions">
          <span className="status-dot" />
          <span>{apiStatus}</span>
          <button type="button" className="login-button">
            Dang nhap
          </button>
        </div>
      </header>

      <section className="workspace">
        <aside className="social-panel" aria-label="Bang tin gia">
          <div className="panel-summary">
            <div>
              <span>{locations.length}</span>
              <small>Diem den</small>
            </div>
            <div>
              <span>{totalReports}</span>
              <small>Bai gia</small>
            </div>
            <div>
              <span>0</span>
              <small>Binh luan</small>
            </div>
          </div>

          <form className="composer" onSubmit={handleSubmit}>
            <div className="composer__header">
              <div className="avatar">PM</div>
              <div>
                <h2>Dang gia moi</h2>
                <p>
                  {clickedPosition
                    ? `Da chon ${clickedPosition[0].toFixed(5)}, ${clickedPosition[1].toFixed(5)}`
                    : "Click len map de chon vi tri ghim bai"}
                </p>
              </div>
            </div>

            <div className="field-grid">
              <label>
                Ten diem den
                <input
                  required
                  value={formData.name}
                  onChange={(event) => updateForm("name", event.target.value)}
                  placeholder="Quan com, cafe, cua hang..."
                />
              </label>
              <label>
                Dia chi
                <input
                  required
                  value={formData.address}
                  onChange={(event) => updateForm("address", event.target.value)}
                  placeholder="So nha, ten duong, quan..."
                />
              </label>
              <label>
                Mon/dich vu
                <input
                  required
                  value={formData.item_name}
                  onChange={(event) => updateForm("item_name", event.target.value)}
                  placeholder="Com dia, ca phe den da..."
                />
              </label>
              <label>
                Gia thuc te
                <input
                  required
                  inputMode="numeric"
                  type="number"
                  value={formData.price}
                  onChange={(event) => updateForm("price", event.target.value)}
                  placeholder="30000"
                />
              </label>
            </div>

            <label>
              Ghi chu review ngan
              <textarea
                value={formData.caption}
                onChange={(event) => updateForm("caption", event.target.value)}
                placeholder="Tam thoi hien thi tren UI, backend chua luu caption."
              />
            </label>

            <label className="image-uploader">
              <input
                type="file"
                accept="image/png,image/jpeg,image/webp"
                onChange={(event) => setImageFile(event.target.files?.[0] ?? null)}
              />
              {imagePreview ? (
                <img src={imagePreview} alt="Anh review dang chon" />
              ) : (
                <span>Chon anh hoa don / mon an</span>
              )}
            </label>

            <div className="composer__footer">
              <span>Binh luan dang khoa de giam rui ro phap ly.</span>
              <button type="submit" disabled={!clickedPosition || isSubmitting}>
                {isSubmitting ? "Dang luu..." : "Dang & ghim"}
              </button>
            </div>
          </form>

          <div className="feed-header">
            <h2>Bang tin gan day</h2>
            <span>Like duoc mo, comment khoa</span>
          </div>

          <div className="feed-list">
            {locations.map((location) => {
              const price = newestPrice(location);
              const active = selectedLocationId === location.id;
              return (
                <button
                  key={location.id}
                  type="button"
                  className={`feed-card${active ? " feed-card--active" : ""}`}
                  onClick={() => setSelectedLocationId(location.id)}
                >
                  {price?.bill_image ? (
                    <img src={imageUrl(price.bill_image)} alt={location.name} />
                  ) : (
                    <div className="feed-card__placeholder">PRICE</div>
                  )}
                  <div className="feed-card__body">
                    <div className="feed-card__title">
                      <strong>{location.name}</strong>
                      {price ? <span>{formatVnd(price.price)}</span> : null}
                    </div>
                    <p>{location.address || "Chua co dia chi"}</p>
                    <div className="feed-card__meta">
                      <span>{price?.item_name ?? "Chua co gia"}</span>
                      <span>{price?.likes ?? 0} likes</span>
                      <span>Comment khoa</span>
                    </div>
                  </div>
                </button>
              );
            })}
          </div>
        </aside>

        <div className="map-stage">
          {selectedLocation ? (
            <div className="selected-place">
              <strong>{selectedLocation.name}</strong>
              <span>
                {newestPrice(selectedLocation)
                  ? formatVnd(newestPrice(selectedLocation)!.price)
                  : "Chua co gia"}
              </span>
            </div>
          ) : null}

          <MapContainer
            center={centerPosition}
            zoom={13}
            scrollWheelZoom
            className="leaflet-map"
          >
            <TileLayer
              attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
              url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
            />

            <MapClickHandler onPick={handlePickPosition} />

            {locations.map((location) => {
              const price = newestPrice(location);
              return (
                <Marker
                  key={location.id}
                  position={[location.latitude, location.longitude]}
                  icon={placeIcon}
                  eventHandlers={{
                    click: () => setSelectedLocationId(location.id),
                  }}
                >
                  <Popup>
                    <article className="map-popup">
                      {price?.bill_image ? (
                        <img src={imageUrl(price.bill_image)} alt={location.name} />
                      ) : null}
                      <h3>{location.name}</h3>
                      <p>{location.address}</p>
                      {price ? (
                        <div className="price-row">
                          <span>{price.item_name}</span>
                          <strong>{formatVnd(price.price)}</strong>
                        </div>
                      ) : null}
                      <div className="popup-actions">
                        <span>{price?.likes ?? 0} likes</span>
                        <span>Comment dang khoa</span>
                      </div>
                    </article>
                  </Popup>
                </Marker>
              );
            })}

            {clickedPosition ? (
              <Marker position={clickedPosition} icon={draftIcon}>
                <Popup closeOnClick={false}>
                  <div className="draft-popup">
                    <strong>Vi tri dang chon</strong>
                    <span>Nhap thong tin o khung ben trai de dang bai.</span>
                  </div>
                </Popup>
              </Marker>
            ) : null}
          </MapContainer>
        </div>
      </section>
    </main>
  );
}
