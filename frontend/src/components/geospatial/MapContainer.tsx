import React, { useState } from "react";
import { Card, CardHeader, CardContent, CardTitle } from "../ui/Card";

export function MapContainer() {
  const [activeLayer, setActiveLayer] = useState("satellite");

  return (
    <Card className="w-full overflow-hidden">
      <CardHeader className="bg-gradient-to-r from-blue-500 to-indigo-600 text-white">
        <div className="flex justify-between items-center w-full">
          <CardTitle className="flex items-center gap-2">
            🌍 Interactive Geospatial Map
          </CardTitle>
          <div className="flex gap-2">
            <button
              onClick={() => setActiveLayer("satellite")}
              className={`px-3 py-1 rounded text-xs transition-colors ${
                activeLayer === "satellite"
                  ? "bg-white text-blue-600"
                  : "bg-blue-400 text-white hover:bg-blue-300"
              }`}
            >
              Satellite
            </button>
            <button
              onClick={() => setActiveLayer("street")}
              className={`px-3 py-1 rounded text-xs transition-colors ${
                activeLayer === "street"
                  ? "bg-white text-blue-600"
                  : "bg-blue-400 text-white hover:bg-blue-300"
              }`}
            >
              Street
            </button>
          </div>
        </div>
      </CardHeader>
      <CardContent className="p-0">
        <div className="w-full h-96 bg-gradient-to-br from-green-100 via-blue-50 to-blue-100 dark:from-gray-800 dark:via-gray-700 dark:to-gray-600 flex items-center justify-center relative overflow-hidden">
          <div className="text-center z-10 bg-white/90 dark:bg-gray-800/90 p-6 rounded-lg backdrop-blur-sm">
            <div className="text-blue-500 dark:text-blue-400 mb-3 text-5xl">
              🗺️
            </div>
            <h3 className="text-lg font-semibold text-gray-700 dark:text-gray-200 mb-2">
              Map Integration Ready
            </h3>
            <p className="text-sm text-gray-500 dark:text-gray-400">
              Ready for Leaflet, Mapbox, or OpenLayers
            </p>
            <p className="mt-3 text-xs text-gray-500">
              Connect with Leaflet, Mapbox, or OpenLayers
            </p>
            <div className="flex justify-center gap-2 text-xs mt-2">
              <span className="px-2 py-1 bg-blue-100 text-blue-700 rounded">
                Leaflet
              </span>
              <span className="px-2 py-1 bg-green-100 text-green-700 rounded">
                Mapbox
              </span>
              <span className="px-2 py-1 bg-purple-100 text-purple-700 rounded">
                OpenLayers
              </span>
            </div>
          </div>

          {/* Mock data points */}
          <div className="absolute top-1/2 left-1/2 w-2 h-2 bg-red-500 rounded-full animate-pulse"></div>
          <div className="absolute top-1/3 left-2/3 w-2 h-2 bg-yellow-500 rounded-full animate-pulse"></div>
          <div className="absolute bottom-1/3 right-1/4 w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
        </div>
      </CardContent>
    </Card>
  );
}
