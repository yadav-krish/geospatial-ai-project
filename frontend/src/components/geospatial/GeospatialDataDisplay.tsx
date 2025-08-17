"use client";

import React from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/Card";

interface GeospatialData {
  [key: string]: unknown;
}

interface GeospatialDataDisplayProps {
  data: GeospatialData;
  analysisType?: string;
}

export default function GeospatialDataDisplay({
  data,
  analysisType,
}: GeospatialDataDisplayProps) {
  if (!data || Object.keys(data).length === 0) {
    return null;
  }

  const renderValue = (value: unknown): React.ReactNode => {
    if (value === null || value === undefined) {
      return <span className="text-gray-400">N/A</span>;
    }

    if (typeof value === "boolean") {
      return (
        <span className={value ? "text-green-600" : "text-red-600"}>
          {value.toString()}
        </span>
      );
    }

    if (typeof value === "number") {
      return <span className="font-mono">{value.toLocaleString()}</span>;
    }

    if (typeof value === "string") {
      return <span>{value}</span>;
    }

    if (Array.isArray(value)) {
      return (
        <div className="space-y-1">
          {value.slice(0, 5).map((item, index) => (
            <div
              key={index}
              className="text-sm pl-2 border-l-2 border-gray-200"
            >
              {renderValue(item)}
            </div>
          ))}
          {value.length > 5 && (
            <div className="text-xs text-gray-500">
              ... and {value.length - 5} more items
            </div>
          )}
        </div>
      );
    }

    if (typeof value === "object") {
      return (
        <div className="space-y-2">
          {Object.entries(value as Record<string, unknown>)
            .slice(0, 5)
            .map(([key, val]) => (
              <div key={key} className="flex justify-between items-start">
                <span className="text-sm font-medium text-gray-600 capitalize">
                  {key.replace(/_/g, " ")}:
                </span>
                <div className="ml-2 text-right">{renderValue(val)}</div>
              </div>
            ))}
        </div>
      );
    }

    return <span>{String(value)}</span>;
  };

  // Special handling for different data types
  if (data.message && typeof data.message === "string") {
    // This is a text-based analysis result
    return (
      <Card className="mt-3 border-blue-200 bg-blue-50">
        <CardHeader className="pb-2">
          <CardTitle className="text-sm text-blue-800 flex items-center">
            📊 {analysisType ? `${analysisType} Analysis` : "Analysis Result"}
          </CardTitle>
        </CardHeader>
        <CardContent className="pt-0">
          <div className="text-sm text-blue-900 whitespace-pre-wrap">
            {data.message}
          </div>
        </CardContent>
      </Card>
    );
  }

  // Handle river/geographic data
  if (data.geometry || data.name || data.bbox) {
    return (
      <Card className="mt-3 border-green-200 bg-green-50">
        <CardHeader className="pb-2">
          <CardTitle className="text-sm text-green-800 flex items-center">
            🌊 Geographic Data
          </CardTitle>
        </CardHeader>
        <CardContent className="pt-0 space-y-2">
          {data.name && (
            <div className="flex justify-between">
              <span className="font-medium">Name:</span>
              <span className="capitalize">{String(data.name)}</span>
            </div>
          )}
          {data.bbox && Array.isArray(data.bbox) && (
            <div className="flex justify-between">
              <span className="font-medium">Bounding Box:</span>
              <span className="font-mono text-xs">
                [{(data.bbox as number[]).map((n) => n.toFixed(2)).join(", ")}]
              </span>
            </div>
          )}
          {data.geometry && (
            <div className="flex justify-between">
              <span className="font-medium">Features:</span>
              <span>
                {Array.isArray(data.geometry)
                  ? (data.geometry as unknown[]).length
                  : 1}{" "}
                feature(s)
              </span>
            </div>
          )}
        </CardContent>
      </Card>
    );
  }

  // Handle satellite/imagery data
  if (data.results || data.scenes || data.images) {
    const results = (data.results || data.scenes || data.images) as unknown[];
    return (
      <Card className="mt-3 border-purple-200 bg-purple-50">
        <CardHeader className="pb-2">
          <CardTitle className="text-sm text-purple-800 flex items-center">
            🛰️ Satellite Data
          </CardTitle>
        </CardHeader>
        <CardContent className="pt-0">
          <div className="flex justify-between">
            <span className="font-medium">Images Found:</span>
            <span>{Array.isArray(results) ? results.length : 0}</span>
          </div>
          {Array.isArray(results) && results.length > 0 && (
            <div className="mt-2 text-xs text-purple-700">
              Click "Create Visualization" to view image details
            </div>
          )}
        </CardContent>
      </Card>
    );
  }

  // Handle water quality data
  if (
    data.ph ||
    data.dissolved_oxygen ||
    data.pollution_level ||
    data.quality_score ||
    data.toxicity_level ||
    data.heavy_metals ||
    data.toxicity_assessment
  ) {
    return (
      <Card className="mt-3 border-blue-200 bg-blue-50">
        <CardHeader className="pb-2">
          <CardTitle className="text-sm text-blue-800 flex items-center">
            🌊 Water Quality & Toxicity Analysis - {data.river_name || "River"}
          </CardTitle>
        </CardHeader>
        <CardContent className="pt-0 space-y-3">
          {/* Basic Water Quality Parameters */}
          <div className="grid grid-cols-2 gap-2 text-sm">
            {data.ph && (
              <div className="flex justify-between">
                <span className="font-medium">pH Level:</span>
                <span
                  className={`${
                    Number(data.ph) >= 6.5 && Number(data.ph) <= 8.5
                      ? "text-green-600"
                      : "text-red-600"
                  }`}
                >
                  {data.ph}
                </span>
              </div>
            )}
            {data.dissolved_oxygen && (
              <div className="flex justify-between">
                <span className="font-medium">Dissolved O₂:</span>
                <span>{data.dissolved_oxygen} mg/L</span>
              </div>
            )}
            {data.pollution_level && (
              <div className="flex justify-between">
                <span className="font-medium">Pollution:</span>
                <span
                  className={`${
                    data.pollution_level === "Low"
                      ? "text-green-600"
                      : data.pollution_level === "Moderate"
                      ? "text-yellow-600"
                      : "text-red-600"
                  }`}
                >
                  {String(data.pollution_level)}
                </span>
              </div>
            )}
            {data.quality_score && (
              <div className="flex justify-between">
                <span className="font-medium">Quality Score:</span>
                <span
                  className={`${
                    Number(data.quality_score) >= 7
                      ? "text-green-600"
                      : Number(data.quality_score) >= 5
                      ? "text-yellow-600"
                      : "text-red-600"
                  }`}
                >
                  {data.quality_score}/10
                </span>
              </div>
            )}
            {data.temperature && (
              <div className="flex justify-between">
                <span className="font-medium">Temperature:</span>
                <span>{data.temperature}°C</span>
              </div>
            )}
            {data.turbidity && (
              <div className="flex justify-between">
                <span className="font-medium">Turbidity:</span>
                <span>{data.turbidity} NTU</span>
              </div>
            )}
          </div>

          {/* Toxicity Assessment */}
          {data.toxicity_level && (
            <div className="border-t pt-2">
              <h4 className="font-semibold text-red-800 mb-2">
                ⚠️ Toxicity Assessment
              </h4>
              <div className="flex justify-between text-sm">
                <span className="font-medium">Toxicity Level:</span>
                <span
                  className={`font-bold ${
                    data.toxicity_level === "Low"
                      ? "text-green-600"
                      : data.toxicity_level === "Moderate"
                      ? "text-yellow-600"
                      : "text-red-600"
                  }`}
                >
                  {String(data.toxicity_level)}
                </span>
              </div>
            </div>
          )}

          {/* Heavy Metals */}
          {data.heavy_metals && typeof data.heavy_metals === "object" && (
            <div className="border-t pt-2">
              <h4 className="font-semibold text-purple-800 mb-2">
                🧪 Heavy Metals (mg/L)
              </h4>
              <div className="grid grid-cols-2 gap-1 text-xs">
                {Object.entries(
                  data.heavy_metals as Record<string, unknown>
                ).map(([metal, value]) => (
                  <div key={metal} className="flex justify-between">
                    <span className="capitalize">{metal}:</span>
                    <span
                      className={
                        Number(value) > 0.05
                          ? "text-red-600 font-bold"
                          : "text-gray-600"
                      }
                    >
                      {Number(value).toFixed(3)}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Bacterial Contamination */}
          {data.bacterial_contamination &&
            typeof data.bacterial_contamination === "object" && (
              <div className="border-t pt-2">
                <h4 className="font-semibold text-orange-800 mb-2">
                  🦠 Bacterial Contamination
                </h4>
                <div className="grid grid-cols-1 gap-1 text-xs">
                  {Object.entries(
                    data.bacterial_contamination as Record<string, unknown>
                  ).map(([bacteria, value]) => (
                    <div key={bacteria} className="flex justify-between">
                      <span className="capitalize">
                        {bacteria.replace("_", " ")}:
                      </span>
                      <span
                        className={
                          Number(value) > 1000
                            ? "text-red-600 font-bold"
                            : "text-gray-600"
                        }
                      >
                        {Number(value).toLocaleString()} CFU/100ml
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            )}

          {/* Health Impact */}
          {data.toxicity_assessment &&
            typeof data.toxicity_assessment === "object" &&
            (data.toxicity_assessment as any).health_impact && (
              <div className="border-t pt-2">
                <h4 className="font-semibold text-red-800 mb-2">
                  🏥 Health Impact Assessment
                </h4>
                <p className="text-xs text-red-700 bg-red-100 p-2 rounded">
                  {String((data.toxicity_assessment as any).health_impact)}
                </p>
              </div>
            )}
        </CardContent>
      </Card>
    );
  }

  // Handle flood risk data
  if (data.risk_level || data.probability || data.affected_population) {
    return (
      <Card className="mt-3 border-red-200 bg-red-50">
        <CardHeader className="pb-2">
          <CardTitle className="text-sm text-red-800 flex items-center">
            ⚠️ Flood Risk Assessment - {data.river_name || "Region"}
          </CardTitle>
        </CardHeader>
        <CardContent className="pt-0 space-y-2">
          <div className="grid grid-cols-2 gap-2 text-sm">
            {data.risk_level && (
              <div className="flex justify-between">
                <span className="font-medium">Risk Level:</span>
                <span
                  className={`${
                    data.risk_level === "Low"
                      ? "text-green-600"
                      : data.risk_level === "Moderate"
                      ? "text-yellow-600"
                      : "text-red-600"
                  }`}
                >
                  {String(data.risk_level)}
                </span>
              </div>
            )}
            {data.probability && (
              <div className="flex justify-between">
                <span className="font-medium">Probability:</span>
                <span>{data.probability}%</span>
              </div>
            )}
            {data.affected_population && (
              <div className="flex justify-between">
                <span className="font-medium">Population at Risk:</span>
                <span>{Number(data.affected_population).toLocaleString()}</span>
              </div>
            )}
            {data.vulnerable_area_km2 && (
              <div className="flex justify-between">
                <span className="font-medium">Vulnerable Area:</span>
                <span>
                  {Number(data.vulnerable_area_km2).toLocaleString()} km²
                </span>
              </div>
            )}
            {data.evacuation_time && (
              <div className="flex justify-between">
                <span className="font-medium">Evacuation Time:</span>
                <span>{String(data.evacuation_time)}</span>
              </div>
            )}
          </div>
        </CardContent>
      </Card>
    );
  }

  // Handle crop suitability data
  if (data.crop_type || data.suitability_score || data.yield_potential) {
    return (
      <Card className="mt-3 border-green-200 bg-green-50">
        <CardHeader className="pb-2">
          <CardTitle className="text-sm text-green-800 flex items-center">
            � Crop Suitability - {data.crop_type || "Crop"} Analysis
          </CardTitle>
        </CardHeader>
        <CardContent className="pt-0 space-y-2">
          <div className="grid grid-cols-2 gap-2 text-sm">
            {data.suitability_score && (
              <div className="flex justify-between">
                <span className="font-medium">Suitability:</span>
                <span
                  className={`${
                    Number(data.suitability_score) >= 7
                      ? "text-green-600"
                      : "text-yellow-600"
                  }`}
                >
                  {data.suitability_score}/10
                </span>
              </div>
            )}
            {data.yield_potential && (
              <div className="flex justify-between">
                <span className="font-medium">Yield Potential:</span>
                <span>{String(data.yield_potential)}</span>
              </div>
            )}
            {data.growing_season && (
              <div className="flex justify-between">
                <span className="font-medium">Season:</span>
                <span>{String(data.growing_season)}</span>
              </div>
            )}
            {data.irrigation_required && (
              <div className="flex justify-between">
                <span className="font-medium">Irrigation:</span>
                <span>{String(data.irrigation_required)}</span>
              </div>
            )}
          </div>
        </CardContent>
      </Card>
    );
  }

  // Handle weather data
  if (data.temperature || data.humidity || data.wind_speed) {
    return (
      <Card className="mt-3 border-yellow-200 bg-yellow-50">
        <CardHeader className="pb-2">
          <CardTitle className="text-sm text-yellow-800 flex items-center">
            🌤️ Weather Data - {String(data.location || "Current Location")}
          </CardTitle>
        </CardHeader>
        <CardContent className="pt-0 space-y-2">
          <div className="grid grid-cols-2 gap-2 text-sm">
            {data.temperature && (
              <div className="flex justify-between">
                <span className="font-medium">Temperature:</span>
                <span>{data.temperature}°C</span>
              </div>
            )}
            {data.humidity && (
              <div className="flex justify-between">
                <span className="font-medium">Humidity:</span>
                <span>{data.humidity}%</span>
              </div>
            )}
            {data.wind_speed && (
              <div className="flex justify-between">
                <span className="font-medium">Wind Speed:</span>
                <span>
                  {data.wind_speed} km/h {data.wind_direction}
                </span>
              </div>
            )}
            {data.pressure && (
              <div className="flex justify-between">
                <span className="font-medium">Pressure:</span>
                <span>{data.pressure} hPa</span>
              </div>
            )}
            {data.rainfall_24h && (
              <div className="flex justify-between">
                <span className="font-medium">Rainfall (24h):</span>
                <span>{data.rainfall_24h}mm</span>
              </div>
            )}
            {data.weather_condition && (
              <div className="flex justify-between">
                <span className="font-medium">Condition:</span>
                <span>{String(data.weather_condition)}</span>
              </div>
            )}
          </div>
        </CardContent>
      </Card>
    );
  }

  // Handle soil data
  if (data.ph || data.organic_matter || data.fertility_score) {
    return (
      <Card className="mt-3 border-amber-200 bg-amber-50">
        <CardHeader className="pb-2">
          <CardTitle className="text-sm text-amber-800 flex items-center">
            🏞️ Soil Analysis
          </CardTitle>
        </CardHeader>
        <CardContent className="pt-0 space-y-2">
          <div className="grid grid-cols-2 gap-2 text-sm">
            {data.ph && (
              <div className="flex justify-between">
                <span className="font-medium">pH Level:</span>
                <span
                  className={`${
                    Number(data.ph) >= 6.0 && Number(data.ph) <= 7.5
                      ? "text-green-600"
                      : "text-yellow-600"
                  }`}
                >
                  {data.ph}
                </span>
              </div>
            )}
            {data.fertility_score && (
              <div className="flex justify-between">
                <span className="font-medium">Fertility:</span>
                <span
                  className={`${
                    Number(data.fertility_score) >= 7
                      ? "text-green-600"
                      : "text-yellow-600"
                  }`}
                >
                  {data.fertility_score}/10
                </span>
              </div>
            )}
            {data.organic_matter && (
              <div className="flex justify-between">
                <span className="font-medium">Organic Matter:</span>
                <span>{data.organic_matter}%</span>
              </div>
            )}
            {data.soil_type && (
              <div className="flex justify-between">
                <span className="font-medium">Soil Type:</span>
                <span>{String(data.soil_type)}</span>
              </div>
            )}
            {data.nitrogen && (
              <div className="flex justify-between">
                <span className="font-medium">Nitrogen:</span>
                <span>{data.nitrogen} kg/ha</span>
              </div>
            )}
            {data.drainage && (
              <div className="flex justify-between">
                <span className="font-medium">Drainage:</span>
                <span>{String(data.drainage)}</span>
              </div>
            )}
          </div>
        </CardContent>
      </Card>
    );
  }

  // Generic data display
  return (
    <Card className="mt-3 border-gray-200 bg-gray-50">
      <CardHeader className="pb-2">
        <CardTitle className="text-sm text-gray-800 flex items-center">
          📋 Data Result
        </CardTitle>
      </CardHeader>
      <CardContent className="pt-0 space-y-2">{renderValue(data)}</CardContent>
    </Card>
  );
}
