import os
import pickle
import hashlib
import time
from functools import wraps
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import multiprocessing as mp
import geopandas as gpd
import json
from datetime import datetime, timedelta

class CacheManager:
    """Cache manager for repeated queries"""
    
    def __init__(self, cache_dir="cache"):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)
        self.cache_expiry_hours = 24  # Cache expires after 24 hours
    
    def _get_cache_key(self, func_name, *args, **kwargs):
        """Generate cache key from function name and arguments"""
        key_data = f"{func_name}_{str(args)}_{str(sorted(kwargs.items()))}"
        return hashlib.md5(key_data.encode()).hexdigest()
    
    def _get_cache_path(self, cache_key):
        """Get cache file path"""
        return os.path.join(self.cache_dir, f"{cache_key}.cache")
    
    def _is_cache_valid(self, cache_path):
        """Check if cache is still valid"""
        if not os.path.exists(cache_path):
            return False
        
        file_time = datetime.fromtimestamp(os.path.getmtime(cache_path))
        expiry_time = datetime.now() - timedelta(hours=self.cache_expiry_hours)
        
        return file_time > expiry_time
    
    def get(self, func_name, *args, **kwargs):
        """Get cached result if available and valid"""
        cache_key = self._get_cache_key(func_name, *args, **kwargs)
        cache_path = self._get_cache_path(cache_key)
        
        if self._is_cache_valid(cache_path):
            try:
                with open(cache_path, 'rb') as f:
                    cached_data = pickle.load(f)
                print(f"📦 Cache hit for {func_name}")
                return cached_data
            except Exception as e:
                print(f"⚠️ Cache read error: {e}")
        
        return None
    
    def set(self, func_name, result, *args, **kwargs):
        """Cache the result"""
        cache_key = self._get_cache_key(func_name, *args, **kwargs)
        cache_path = self._get_cache_path(cache_key)
        
        try:
            with open(cache_path, 'wb') as f:
                pickle.dump(result, f)
            print(f"💾 Cached result for {func_name}")
        except Exception as e:
            print(f"⚠️ Cache write error: {e}")
    
    def clear_expired(self):
        """Clear expired cache files"""
        cleared_count = 0
        for filename in os.listdir(self.cache_dir):
            if filename.endswith('.cache'):
                cache_path = os.path.join(self.cache_dir, filename)
                if not self._is_cache_valid(cache_path):
                    os.remove(cache_path)
                    cleared_count += 1
        
        print(f"🧹 Cleared {cleared_count} expired cache files")
        return cleared_count

# Global cache manager instance
cache_manager = CacheManager()

def cached(func):
    """Decorator to add caching to functions"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Try to get from cache first
        cached_result = cache_manager.get(func.__name__, *args, **kwargs)
        if cached_result is not None:
            return cached_result
        
        # Execute function and cache result
        start_time = time.time()
        result = func(*args, **kwargs)
        execution_time = time.time() - start_time
        
        # Cache the result
        cache_manager.set(func.__name__, result, *args, **kwargs)
        
        print(f"⏱️ {func.__name__} executed in {execution_time:.2f}s")
        return result
    
    return wrapper

def parallel_process_regions(regions_list, processing_function, max_workers=None):
    """Process multiple regions in parallel"""
    if max_workers is None:
        max_workers = min(len(regions_list), mp.cpu_count())
    
    print(f"🔄 Processing {len(regions_list)} regions with {max_workers} workers...")
    
    start_time = time.time()
    results = []
    
    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        future_to_region = {
            executor.submit(processing_function, region): region 
            for region in regions_list
        }
        
        for future in future_to_region:
            try:
                result = future.result(timeout=300)  # 5 minute timeout
                results.append(result)
            except Exception as e:
                region = future_to_region[future]
                print(f"❌ Error processing region {region}: {e}")
                results.append({"error": str(e), "region": region})
    
    execution_time = time.time() - start_time
    print(f"✅ Parallel processing completed in {execution_time:.2f}s")
    
    return results

def optimize_geodataframe(gdf, simplify_tolerance=0.001):
    """Optimize GeoDataFrame for better performance"""
    print("🔧 Optimizing GeoDataFrame...")
    
    original_size = len(gdf)
    original_memory = gdf.memory_usage(deep=True).sum()
    
    # Remove invalid geometries
    gdf = gdf[gdf.geometry.is_valid]
    
    # Simplify geometries if tolerance is provided
    if simplify_tolerance > 0:
        gdf['geometry'] = gdf.geometry.simplify(simplify_tolerance)
    
    # Optimize column data types
    for col in gdf.columns:
        if col != 'geometry':
            if gdf[col].dtype == 'object':
                try:
                    gdf[col] = gdf[col].astype('category')
                except:
                    pass
    
    optimized_memory = gdf.memory_usage(deep=True).sum()
    memory_reduction = (original_memory - optimized_memory) / original_memory * 100
    
    print(f"📊 Optimization complete:")
    print(f"   • Records: {original_size} → {len(gdf)}")
    print(f"   • Memory reduction: {memory_reduction:.1f}%")
    
    return gdf

def progressive_loading_strategy(bbox, chunk_size=0.5):
    """Load large datasets progressively"""
    minx, miny, maxx, maxy = bbox
    
    # Calculate chunks
    x_chunks = int((maxx - minx) / chunk_size) + 1
    y_chunks = int((maxy - miny) / chunk_size) + 1
    
    chunks = []
    for i in range(x_chunks):
        for j in range(y_chunks):
            chunk_minx = minx + i * chunk_size
            chunk_maxx = min(minx + (i + 1) * chunk_size, maxx)
            chunk_miny = miny + j * chunk_size
            chunk_maxy = min(miny + (j + 1) * chunk_size, maxy)
            
            chunks.append([chunk_minx, chunk_miny, chunk_maxx, chunk_maxy])
    
    print(f"📦 Created {len(chunks)} progressive loading chunks")
    return chunks

class MemoryOptimizer:
    """Memory optimization utilities"""
    
    @staticmethod
    def monitor_memory_usage():
        """Monitor current memory usage"""
        import psutil
        process = psutil.Process()
        memory_info = process.memory_info()
        
        return {
            "rss_mb": memory_info.rss / 1024 / 1024,
            "vms_mb": memory_info.vms / 1024 / 1024,
            "percent": process.memory_percent()
        }
    
    @staticmethod
    def clear_memory():
        """Clear unnecessary memory"""
        import gc
        gc.collect()
        print("🧹 Memory cleanup completed")
    
    @staticmethod
    def geodataframe_memory_usage(gdf):
        """Analyze GeoDataFrame memory usage"""
        memory_usage = gdf.memory_usage(deep=True)
        total_memory = memory_usage.sum()
        
        print(f"📊 GeoDataFrame Memory Usage:")
        print(f"   • Total: {total_memory / 1024 / 1024:.2f} MB")
        print(f"   • Geometry: {memory_usage['geometry'] / 1024 / 1024:.2f} MB")
        
        for col in gdf.columns:
            if col != 'geometry':
                print(f"   • {col}: {memory_usage[col] / 1024 / 1024:.2f} MB")
        
        return memory_usage

def benchmark_performance(func, *args, **kwargs):
    """Benchmark function performance"""
    print(f"⏱️ Benchmarking {func.__name__}...")
    
    # Memory before
    memory_before = MemoryOptimizer.monitor_memory_usage()
    
    # Time execution
    start_time = time.time()
    result = func(*args, **kwargs)
    end_time = time.time()
    
    # Memory after
    memory_after = MemoryOptimizer.monitor_memory_usage()
    
    # Calculate metrics
    execution_time = end_time - start_time
    memory_delta = memory_after['rss_mb'] - memory_before['rss_mb']
    
    print(f"📊 Performance Results:")
    print(f"   • Execution Time: {execution_time:.2f} seconds")
    print(f"   • Memory Usage: {memory_delta:+.2f} MB")
    print(f"   • Final Memory: {memory_after['rss_mb']:.2f} MB ({memory_after['percent']:.1f}%)")
    
    return {
        "result": result,
        "execution_time": execution_time,
        "memory_delta": memory_delta,
        "memory_final": memory_after
    }
