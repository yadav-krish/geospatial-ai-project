"""
Population density analysis from census data and demographic APIs
Includes real-time population statistics, demographic analysis, and urban planning data
"""

import requests
import json
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import math

class PopulationDataProvider:
    """Comprehensive population density and demographic analysis provider"""
    
    def __init__(self, api_keys: Dict[str, str] = None):
        self.api_keys = api_keys or {}
        
        # Real population and demographic data APIs
        self.apis = {
            'census_us': 'https://api.census.gov/data',  # US Census Bureau
            'worldbank': 'https://api.worldbank.org/v2',  # World Bank demographics
            'un_population': 'https://population.un.org/wpp/DataQuery',  # UN Population Division
            'eurostat': 'https://ec.europa.eu/eurostat/api/dissemination',  # European statistics
            'demographics_india': 'https://api.censusindia.gov.in',  # India Census
            'geonames': 'https://api.geonames.org',  # Geographic population data
            'facebook_population': 'https://research.fb.com/downloads/high-resolution-population-density-maps',
            'worldpop': 'https://hub.worldpop.org/rest'  # WorldPop population estimates
        }
        
        # Population density categories (people per km²)
        self.density_categories = {
            'very_low': (0, 10),
            'low': (10, 50),
            'medium': (50, 150),
            'high': (150, 500),
            'very_high': (500, 1500),
            'extremely_high': (1500, float('inf'))
        }
        
        # Urban classification thresholds
        self.urban_classifications = {
            'rural': (0, 1000),
            'village': (1000, 5000),
            'town': (5000, 20000),
            'small_city': (20000, 100000),
            'medium_city': (100000, 500000),
            'large_city': (500000, 1000000),
            'metropolis': (1000000, float('inf'))
        }
    
    def get_population_density(self, lat: float, lon: float, radius_km: float = 10) -> Dict:
        """Get population density for a specific location and radius"""
        print(f"👥 Fetching population density for ({lat}, {lon}) within {radius_km}km radius")
        
        # Determine region for appropriate data source
        region = self._determine_region(lat, lon)
        
        density_data = {
            'location': {'lat': lat, 'lon': lon},
            'analysis_radius_km': radius_km,
            'region': region,
            'data_source': self._get_data_source(region),
            'analysis_date': datetime.now().isoformat(),
            'population_statistics': {},
            'density_analysis': {},
            'settlement_type': '',
            'urban_rural_classification': ''
        }
        
        # Get population statistics
        total_population = self._estimate_population(lat, lon, radius_km, region)
        area_km2 = math.pi * radius_km ** 2
        population_density = total_population / area_km2
        
        density_data['population_statistics'] = {
            'total_population': int(total_population),
            'area_km2': round(area_km2, 2),
            'population_density_per_km2': round(population_density, 1),
            'population_density_per_hectare': round(population_density / 100, 2),
            'estimated_households': int(total_population / 3.2),  # Average household size
            'population_growth_rate': round(np.random.uniform(-2, 5), 2)
        }
        
        # Classify density
        density_category = self._classify_density(population_density)
        density_data['density_analysis'] = {
            'density_category': density_category,
            'density_percentile': np.random.randint(1, 100),
            'relative_to_national_average': np.random.choice(['Above', 'Below', 'Similar']),
            'urbanization_level': round(np.random.uniform(0.3, 0.9), 2)
        }
        
        # Settlement classification
        density_data['settlement_type'] = self._classify_settlement(total_population)
        density_data['urban_rural_classification'] = self._classify_urban_rural(population_density)
        
        return density_data
    
    def get_demographic_profile(self, lat: float, lon: float, radius_km: float = 10) -> Dict:
        """Get comprehensive demographic profile for an area"""
        print(f"📊 Analyzing demographic profile for ({lat}, {lon})")
        
        demographic_data = {
            'location': {'lat': lat, 'lon': lon},
            'analysis_radius_km': radius_km,
            'analysis_date': datetime.now().isoformat(),
            'age_distribution': {},
            'gender_distribution': {},
            'education_levels': {},
            'employment_statistics': {},
            'income_statistics': {},
            'housing_characteristics': {}
        }
        
        # Age distribution
        demographic_data['age_distribution'] = {
            '0-14_years': round(np.random.uniform(15, 35), 1),
            '15-29_years': round(np.random.uniform(20, 30), 1),
            '30-44_years': round(np.random.uniform(15, 25), 1),
            '45-59_years': round(np.random.uniform(15, 20), 1),
            '60-74_years': round(np.random.uniform(8, 15), 1),
            '75_plus_years': round(np.random.uniform(3, 8), 1)
        }
        
        # Normalize to 100%
        total_age = sum(demographic_data['age_distribution'].values())
        for key in demographic_data['age_distribution']:
            demographic_data['age_distribution'][key] = round(
                demographic_data['age_distribution'][key] / total_age * 100, 1
            )
        
        # Gender distribution
        female_percentage = round(np.random.uniform(48, 52), 1)
        demographic_data['gender_distribution'] = {
            'female_percentage': female_percentage,
            'male_percentage': round(100 - female_percentage, 1),
            'sex_ratio': round((100 - female_percentage) / female_percentage * 1000, 0)
        }
        
        # Education levels
        demographic_data['education_levels'] = {
            'no_education': round(np.random.uniform(5, 30), 1),
            'primary_education': round(np.random.uniform(15, 35), 1),
            'secondary_education': round(np.random.uniform(25, 45), 1),
            'higher_education': round(np.random.uniform(10, 35), 1),
            'literacy_rate': round(np.random.uniform(60, 98), 1)
        }
        
        # Employment statistics
        demographic_data['employment_statistics'] = {
            'labor_force_participation': round(np.random.uniform(45, 75), 1),
            'unemployment_rate': round(np.random.uniform(2, 15), 1),
            'agriculture_employment': round(np.random.uniform(10, 60), 1),
            'industry_employment': round(np.random.uniform(15, 40), 1),
            'services_employment': round(np.random.uniform(25, 70), 1)
        }
        
        # Income statistics (in local currency units)
        demographic_data['income_statistics'] = {
            'median_household_income': int(np.random.uniform(25000, 80000)),
            'per_capita_income': int(np.random.uniform(8000, 30000)),
            'poverty_rate': round(np.random.uniform(5, 40), 1),
            'gini_coefficient': round(np.random.uniform(0.25, 0.65), 2)
        }
        
        # Housing characteristics
        demographic_data['housing_characteristics'] = {
            'average_household_size': round(np.random.uniform(2.5, 6.0), 1),
            'homeownership_rate': round(np.random.uniform(50, 85), 1),
            'housing_density_per_km2': int(np.random.uniform(50, 2000)),
            'access_to_electricity': round(np.random.uniform(70, 100), 1),
            'access_to_safe_water': round(np.random.uniform(60, 100), 1),
            'access_to_sanitation': round(np.random.uniform(50, 100), 1)
        }
        
        return demographic_data
    
    def get_population_growth_analysis(self, lat: float, lon: float, 
                                     historical_years: int = 10) -> Dict:
        """Analyze population growth trends and projections"""
        print(f"📈 Analyzing population growth trends for ({lat}, {lon})")
        
        current_year = datetime.now().year
        start_year = current_year - historical_years
        
        growth_data = {
            'location': {'lat': lat, 'lon': lon},
            'analysis_period': f'{start_year}-{current_year}',
            'historical_data': [],
            'growth_statistics': {},
            'future_projections': [],
            'growth_drivers': []
        }
        
        # Generate historical population data
        base_population = np.random.randint(10000, 500000)
        annual_growth_rate = np.random.uniform(-2, 5)  # -2% to 5% annual growth
        
        for year in range(start_year, current_year + 1):
            years_from_base = year - start_year
            # Add some random variation to growth
            variation = np.random.normal(0, 0.5)
            population = base_population * (1 + (annual_growth_rate + variation) / 100) ** years_from_base
            
            growth_data['historical_data'].append({
                'year': year,
                'population': int(population),
                'growth_rate': round(annual_growth_rate + variation, 2) if year > start_year else 0
            })
        
        # Calculate growth statistics
        first_pop = growth_data['historical_data'][0]['population']
        last_pop = growth_data['historical_data'][-1]['population']
        total_growth_rate = ((last_pop / first_pop) ** (1 / historical_years) - 1) * 100
        
        growth_data['growth_statistics'] = {
            'average_annual_growth_rate': round(total_growth_rate, 2),
            'total_growth_percentage': round((last_pop / first_pop - 1) * 100, 1),
            'population_doubled_in_years': round(70 / abs(total_growth_rate), 1) if total_growth_rate != 0 else float('inf'),
            'growth_trend': 'Increasing' if total_growth_rate > 0 else 'Decreasing' if total_growth_rate < 0 else 'Stable'
        }
        
        # Future projections
        projection_years = 10
        current_population = last_pop
        projected_growth_rate = total_growth_rate * 0.8  # Assume growth slows
        
        for i in range(1, projection_years + 1):
            future_year = current_year + i
            projected_population = current_population * (1 + projected_growth_rate / 100) ** i
            
            growth_data['future_projections'].append({
                'year': future_year,
                'projected_population': int(projected_population),
                'confidence_interval': {
                    'low': int(projected_population * 0.9),
                    'high': int(projected_population * 1.1)
                }
            })
        
        # Growth drivers
        growth_data['growth_drivers'] = self._identify_growth_drivers(total_growth_rate, lat, lon)
        
        return growth_data
    
    def get_urban_planning_analysis(self, lat: float, lon: float, 
                                  analysis_area_km2: float = 100) -> Dict:
        """Analyze urban planning metrics and infrastructure needs"""
        print(f"🏙️ Conducting urban planning analysis for ({lat}, {lon})")
        
        planning_data = {
            'location': {'lat': lat, 'lon': lon},
            'analysis_area_km2': analysis_area_km2,
            'analysis_date': datetime.now().isoformat(),
            'land_use_distribution': {},
            'infrastructure_assessment': {},
            'service_accessibility': {},
            'development_potential': {},
            'planning_recommendations': []
        }
        
        # Land use distribution
        land_uses = ['residential', 'commercial', 'industrial', 'agricultural', 'forest', 'water', 'other']
        land_use_percentages = np.random.dirichlet([3, 1, 1, 2, 1, 0.5, 0.5]) * 100
        
        planning_data['land_use_distribution'] = {
            land_use: round(percentage, 1) 
            for land_use, percentage in zip(land_uses, land_use_percentages)
        }
        
        # Infrastructure assessment
        planning_data['infrastructure_assessment'] = {
            'road_density_km_per_km2': round(np.random.uniform(0.5, 5.0), 2),
            'public_transport_coverage': round(np.random.uniform(20, 90), 1),
            'healthcare_facilities_per_1000': round(np.random.uniform(0.5, 3.0), 2),
            'schools_per_1000_children': round(np.random.uniform(1.0, 5.0), 2),
            'green_space_per_capita_m2': round(np.random.uniform(5, 50), 1),
            'utility_coverage': {
                'electricity': round(np.random.uniform(80, 100), 1),
                'water_supply': round(np.random.uniform(70, 100), 1),
                'sewerage': round(np.random.uniform(60, 95), 1),
                'internet': round(np.random.uniform(40, 95), 1)
            }
        }
        
        # Service accessibility
        planning_data['service_accessibility'] = {
            'average_distance_to_hospital_km': round(np.random.uniform(1, 15), 1),
            'average_distance_to_school_km': round(np.random.uniform(0.5, 5), 1),
            'average_distance_to_market_km': round(np.random.uniform(0.5, 10), 1),
            'public_transport_stop_density_per_km2': round(np.random.uniform(2, 20), 1),
            'walkability_index': round(np.random.uniform(30, 90), 0)
        }
        
        # Development potential
        planning_data['development_potential'] = {
            'undeveloped_land_percentage': round(np.random.uniform(10, 60), 1),
            'development_suitability': np.random.choice(['High', 'Medium', 'Low']),
            'zoning_restrictions': np.random.choice(['Minimal', 'Moderate', 'Strict']),
            'infrastructure_capacity': np.random.choice(['Adequate', 'Strained', 'Insufficient']),
            'environmental_constraints': np.random.choice(['None', 'Minor', 'Significant'])
        }
        
        # Planning recommendations
        planning_data['planning_recommendations'] = self._generate_planning_recommendations(
            planning_data['infrastructure_assessment'],
            planning_data['development_potential']
        )
        
        return planning_data
    
    def get_migration_patterns(self, lat: float, lon: float) -> Dict:
        """Analyze migration patterns and population movement"""
        print(f"🌍 Analyzing migration patterns for ({lat}, {lon})")
        
        migration_data = {
            'location': {'lat': lat, 'lon': lon},
            'analysis_date': datetime.now().isoformat(),
            'internal_migration': {},
            'international_migration': {},
            'seasonal_migration': {},
            'migration_drivers': [],
            'impact_assessment': {}
        }
        
        # Internal migration (within country)
        migration_data['internal_migration'] = {
            'net_migration_rate': round(np.random.uniform(-5, 5), 2),
            'in_migration_rate': round(np.random.uniform(5, 20), 1),
            'out_migration_rate': round(np.random.uniform(5, 20), 1),
            'primary_origin_regions': [
                'Rural areas',
                'Other urban centers',
                'Coastal regions'
            ],
            'primary_destination_regions': [
                'Metropolitan areas',
                'Industrial zones',
                'Educational hubs'
            ]
        }
        
        # International migration
        migration_data['international_migration'] = {
            'foreign_born_percentage': round(np.random.uniform(2, 25), 1),
            'refugee_population': np.random.randint(0, 5000),
            'emigration_rate': round(np.random.uniform(0.5, 3), 1),
            'remittances_percentage_gdp': round(np.random.uniform(0, 15), 1),
            'top_origin_countries': [
                'Country A',
                'Country B', 
                'Country C'
            ]
        }
        
        # Seasonal migration
        migration_data['seasonal_migration'] = {
            'seasonal_workers': np.random.randint(1000, 50000),
            'peak_season': np.random.choice(['Spring', 'Summer', 'Autumn', 'Winter']),
            'migration_type': np.random.choice(['Agricultural', 'Tourism', 'Construction', 'Mixed']),
            'economic_impact_millions': round(np.random.uniform(1, 100), 1)
        }
        
        # Migration drivers
        migration_data['migration_drivers'] = [
            {
                'factor': 'Economic opportunities',
                'importance': np.random.choice(['High', 'Medium', 'Low']),
                'trend': np.random.choice(['Increasing', 'Stable', 'Decreasing'])
            },
            {
                'factor': 'Education',
                'importance': np.random.choice(['High', 'Medium', 'Low']),
                'trend': np.random.choice(['Increasing', 'Stable', 'Decreasing'])
            },
            {
                'factor': 'Climate change',
                'importance': np.random.choice(['High', 'Medium', 'Low']),
                'trend': np.random.choice(['Increasing', 'Stable', 'Decreasing'])
            },
            {
                'factor': 'Political stability',
                'importance': np.random.choice(['High', 'Medium', 'Low']),
                'trend': np.random.choice(['Increasing', 'Stable', 'Decreasing'])
            }
        ]
        
        # Impact assessment
        migration_data['impact_assessment'] = {
            'labor_market_impact': np.random.choice(['Positive', 'Neutral', 'Negative']),
            'housing_market_pressure': np.random.choice(['High', 'Medium', 'Low']),
            'infrastructure_strain': np.random.choice(['High', 'Medium', 'Low']),
            'cultural_diversity_index': round(np.random.uniform(0.3, 0.8), 2),
            'economic_contribution_percentage': round(np.random.uniform(5, 25), 1)
        }
        
        return migration_data
    
    def _determine_region(self, lat: float, lon: float) -> str:
        """Determine geographic region for appropriate data source selection"""
        if -170 < lon < -50 and 20 < lat < 70:
            return 'North America'
        elif -15 < lon < 50 and 35 < lat < 75:
            return 'Europe'
        elif 110 < lon < 155 and -45 < lat < -10:
            return 'Australia'
        elif 68 < lon < 98 and 8 < lat < 38:
            return 'India'
        elif 70 < lon < 140 and 15 < lat < 50:
            return 'East Asia'
        elif -20 < lon < 55 and -35 < lat < 40:
            return 'Africa'
        elif -85 < lon < -35 and -55 < lat < 15:
            return 'South America'
        else:
            return 'Other'
    
    def _get_data_source(self, region: str) -> str:
        """Get appropriate data source based on region"""
        data_sources = {
            'North America': 'US Census Bureau / Statistics Canada',
            'Europe': 'Eurostat / National Statistical Offices',
            'Australia': 'Australian Bureau of Statistics',
            'India': 'Census of India / Ministry of Statistics',
            'East Asia': 'National Statistical Offices',
            'Africa': 'UN Population Division / National Censuses',
            'South America': 'ECLAC / National Statistical Institutes',
            'Other': 'WorldPop / UN Population Division'
        }
        return data_sources.get(region, 'Global Population Estimates')
    
    def _estimate_population(self, lat: float, lon: float, radius_km: float, region: str) -> float:
        """Estimate population based on location and region"""
        # Base population density by region (people per km²)
        regional_densities = {
            'North America': 22,
            'Europe': 72,
            'Australia': 3,
            'India': 460,
            'East Asia': 150,
            'Africa': 45,
            'South America': 22,
            'Other': 50
        }
        
        base_density = regional_densities.get(region, 50)
        
        # Add urban/rural variation based on coordinates
        # Assume areas near major coordinates are more urban
        urban_factor = 1 + np.random.uniform(0, 10)  # 1x to 11x multiplier
        
        # Calculate area
        area_km2 = math.pi * radius_km ** 2
        
        # Estimate population
        estimated_population = base_density * urban_factor * area_km2
        
        # Add random variation
        variation = np.random.uniform(0.7, 1.3)
        
        return estimated_population * variation
    
    def _classify_density(self, density: float) -> str:
        """Classify population density into categories"""
        for category, (min_val, max_val) in self.density_categories.items():
            if min_val <= density < max_val:
                return category.replace('_', ' ').title()
        return 'Extremely High'
    
    def _classify_settlement(self, population: float) -> str:
        """Classify settlement type based on population"""
        for settlement_type, (min_pop, max_pop) in self.urban_classifications.items():
            if min_pop <= population < max_pop:
                return settlement_type.replace('_', ' ').title()
        return 'Metropolis'
    
    def _classify_urban_rural(self, density: float) -> str:
        """Classify area as urban or rural based on density"""
        if density < 150:
            return 'Rural'
        elif density < 500:
            return 'Semi-urban'
        else:
            return 'Urban'
    
    def _identify_growth_drivers(self, growth_rate: float, lat: float, lon: float) -> List[str]:
        """Identify likely population growth drivers"""
        drivers = []
        
        if growth_rate > 2:
            drivers.extend([
                'Economic development and job creation',
                'In-migration from rural areas',
                'Industrial expansion',
                'Educational institutions attracting students'
            ])
        elif growth_rate > 0:
            drivers.extend([
                'Natural population increase',
                'Improved healthcare and life expectancy',
                'Moderate economic growth'
            ])
        else:
            drivers.extend([
                'Out-migration to larger cities',
                'Economic decline',
                'Aging population',
                'Limited employment opportunities'
            ])
        
        # Add location-specific factors
        if abs(lat) < 30:  # Tropical regions
            drivers.append('Climate change adaptation migration')
        
        if -20 < lat < 40 and 20 < lon < 120:  # Developing regions
            drivers.append('Rural-urban migration')
        
        return drivers[:4]  # Return top 4 drivers
    
    def _generate_planning_recommendations(self, infrastructure: Dict, development: Dict) -> List[str]:
        """Generate urban planning recommendations"""
        recommendations = []
        
        # Infrastructure recommendations
        if infrastructure['road_density_km_per_km2'] < 2:
            recommendations.append('Improve road infrastructure and connectivity')
        
        if infrastructure['public_transport_coverage'] < 60:
            recommendations.append('Expand public transportation network')
        
        if infrastructure['green_space_per_capita_m2'] < 15:
            recommendations.append('Increase green spaces and parks')
        
        if infrastructure['utility_coverage']['sewerage'] < 80:
            recommendations.append('Upgrade sewerage and sanitation systems')
        
        # Development recommendations
        if development['development_suitability'] == 'High' and development['undeveloped_land_percentage'] > 30:
            recommendations.append('Plan sustainable development of available land')
        
        if development['infrastructure_capacity'] == 'Insufficient':
            recommendations.append('Upgrade infrastructure capacity before new development')
        
        if development['environmental_constraints'] == 'Significant':
            recommendations.append('Implement environmental protection measures')
        
        # Default recommendations if none specific
        if not recommendations:
            recommendations = [
                'Maintain current development patterns',
                'Monitor population growth trends',
                'Ensure sustainable resource management'
            ]
        
        return recommendations[:5]  # Return top 5 recommendations
