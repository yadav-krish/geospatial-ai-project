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

  // Handle weather data
  if (data.temperature || data.humidity || data.wind_speed) {
    return (
      <Card className="mt-3 border-yellow-200 bg-yellow-50">
        <CardHeader className="pb-2">
          <CardTitle className="text-sm text-yellow-800 flex items-center">
            🌤️ Weather Data
          </CardTitle>
        </CardHeader>
        <CardContent className="pt-0 space-y-2">
          {renderValue(data)}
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
          {renderValue(data)}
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
