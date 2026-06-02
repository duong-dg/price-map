"use client";

import dynamic from "next/dynamic";

const Map = dynamic(() => import("./MapComponent"), {
  ssr: false,
  loading: () => (
    <div className="map-loading">
      <div className="loading-mark" />
      <span>Dang khoi tao ban do gia...</span>
    </div>
  ),
});

export default Map;
