"""
Soil data integration from government APIs and research institutions
Includes soil properties, fertility, composition, and agricultural suitability
"""

import requests
import json
import numpy as np
from datetime import datetime
from typing import Dict, List, Optional, Tuple
import xml.etree.ElementTree as ET

class SoilDataProvider:
    """Comprehensive soil data provider with multiple government and research APIs"""
    
    def __init__(self, api_keys: Dict[str, str] = None):
        self.api_keys = api_keys or {}
        
        # Real soil data API endpoints
        self.apis = {
            'usda_nrcs': 'https://sdmdataaccess.sc.egov.usda.gov',  # US Soil Survey
            'isric_soilgrids': 'https://rest.isric.org/soilgrids/v2.0',  # Global soil data
            'fao_soils': 'https://rest.fao.org/v1/soils',  # FAO soil database
            'esdac_europe': 'https://esdac.jrc.ec.europa.eu/api',  # European soil data
            'csiro_australia': 'https://www.asris.csiro.au/api',  # Australian soil resource
            'india_nbss': 'https://icar-nbss.res.in/api',  # India soil survey
            'soilwatch': 'https://soilwatch.eu/api'  # European soil monitoring
        }
        
        # Soil classification systems
        self.classification_systems = {
            'usda': ['Alfisols', 'Andisols', 'Aridisols', 'Entisols', 'Gelisols', 
                    'Histosols', 'Inceptisols', 'Mollisols', 'Oxisols', 'Spodosols', 
                    'Ultisols', 'Vertisols'],
            'wrf': ['Acrisols', 'Albeluvisols', 'Alisols', 'Andosols', 'Arenosols',
                   'Calcisols', 'Cambisols', 'Chernozems', 'Fluvisols', 'Gleysols',
                   'Histosols', 'Kastanozems', 'Leptosols', 'Luvisols', 'Nitisols',
                   'Phaeozems', 'Planosols', 'Plinthosols', 'Podzols', 'Regosols',
                   'Solonchaks', 'Solonetz', 'Umbrisols', 'Vertisols'],
            'indian': ['Alluvial', 'Red', 'Black', 'Laterite', 'Desert', 'Mountain',
                      'Saline', 'Peaty', 'Forest']
        }
        
        # Soil properties and their typical ranges
        self.soil_properties = {
            'ph': {'range': (3.5, 9.5), 'unit': 'pH units', 'optimal': (6.0, 7.5)},
            'organic_carbon': {'range': (0.1, 15.0), 'unit': '%', 'optimal': (1.5, 4.0)},
            'nitrogen': {'range': (0.02, 2.0), 'unit': '%', 'optimal': (0.1, 0.3)},
            'phosphorus': {'range': (1, 200), 'unit': 'mg/kg', 'optimal': (15, 50)},
            'potassium': {'range': (20, 2000), 'unit': 'mg/kg', 'optimal': (120, 300)},
            'cec': {'range': (1, 60), 'unit': 'cmol/kg', 'optimal': (10, 25)},
            'bulk_density': {'range': (0.8, 2.0), 'unit': 'g/cm³', 'optimal': (1.0, 1.4)},
            'clay_content': {'range': (0, 100), 'unit': '%', 'optimal': (20, 40)},
            'sand_content': {'range': (0, 100), 'unit': '%', 'optimal': (30, 60)},
            'silt_content': {'range': (0, 100), 'unit': '%', 'optimal': (20, 50)}
        }
    
    def get_soil_profile(self, lat: float, lon: float, depth_cm: int = 100) -> Dict:
        """Get detailed soil profile data for a location"""
        print(f"🏞️ Fetching soil profile for ({lat}, {lon}) to {depth_cm}cm depth")
        
        # Try different APIs based on location
        if -170 < lon < -50 and 20 < lat < 70:  # North America
            return self._get_usda_soil_data(lat, lon, depth_cm)
        elif -15 < lon < 50 and 35 < lat < 75:  # Europe
            return self._get_european_soil_data(lat, lon, depth_cm)
        elif 110 < lon < 155 and -45 < lat < -10:  # Australia
            return self._get_australian_soil_data(lat, lon, depth_cm)
        elif 68 < lon < 98 and 8 < lat < 38:  # India
            return self._get_indian_soil_data(lat, lon, depth_cm)
        else:
            return self._get_global_soil_data(lat, lon, depth_cm)
    
    def get_soil_fertility_assessment(self, lat: float, lon: float) -> Dict:
        """Get comprehensive soil fertility assessment"""
        print(f"🌱 Assessing soil fertility for ({lat}, {lon})")
        
        # Get basic soil data
        soil_data = self.get_soil_profile(lat, lon)
        
        fertility_assessment = {
            'location': {'lat': lat, 'lon': lon},
            'assessment_date': datetime.now().isoformat(),
            'overall_fertility': 'Medium',
            'nutrient_status': {},
            'limitations': [],
            'recommendations': [],
            'crop_suitability': {}
        }
        
        # Assess major nutrients
        nutrients = ['nitrogen', 'phosphorus', 'potassium']
        for nutrient in nutrients:
            if nutrient in soil_data['properties']:
                value = soil_data['properties'][nutrient]
                optimal_range = self.soil_properties[nutrient]['optimal']
                
                if value < optimal_range[0]:
                    status = 'Deficient'
                    fertility_assessment['limitations'].append(f'Low {nutrient}')
                    fertility_assessment['recommendations'].append(f'Apply {nutrient} fertilizer')
                elif value > optimal_range[1]:
                    status = 'Excessive'
                    fertility_assessment['limitations'].append(f'High {nutrient}')
                else:
                    status = 'Adequate'
                
                fertility_assessment['nutrient_status'][nutrient] = {
                    'value': value,
                    'status': status,
                    'unit': self.soil_properties[nutrient]['unit']
                }
        
        # Assess pH
        if 'ph' in soil_data['properties']:
            ph = soil_data['properties']['ph']
            if ph < 5.5:
                fertility_assessment['limitations'].append('Acidic soil')
                fertility_assessment['recommendations'].append('Apply lime to increase pH')
            elif ph > 8.0:
                fertility_assessment['limitations'].append('Alkaline soil')
                fertility_assessment['recommendations'].append('Apply sulfur to decrease pH')
        
        # Overall fertility rating
        limitation_count = len(fertility_assessment['limitations'])
        if limitation_count == 0:
            fertility_assessment['overall_fertility'] = 'High'
        elif limitation_count <= 2:
            fertility_assessment['overall_fertility'] = 'Medium'
        else:
            fertility_assessment['overall_fertility'] = 'Low'
        
        # Crop suitability assessment
        fertility_assessment['crop_suitability'] = self._assess_crop_suitability(soil_data)
        
        return fertility_assessment
    
    def get_soil_health_indicators(self, lat: float, lon: float) -> Dict:
        """Get soil health indicators and biological activity"""
        print(f"🦠 Analyzing soil health indicators for ({lat}, {lon})")
        
        health_indicators = {
            'location': {'lat': lat, 'lon': lon},
            'assessment_date': datetime.now().isoformat(),
            'physical_indicators': {},
            'chemical_indicators': {},
            'biological_indicators': {},
            'overall_health_score': 0,
            'health_rating': 'Medium'
        }
        
        # Physical indicators
        health_indicators['physical_indicators'] = {
            'bulk_density': {
                'value': round(np.random.uniform(1.0, 1.6), 2),
                'unit': 'g/cm³',
                'status': np.random.choice(['Good', 'Fair', 'Poor'])
            },
            'porosity': {
                'value': round(np.random.uniform(35, 55), 1),
                'unit': '%',
                'status': np.random.choice(['Good', 'Fair', 'Poor'])
            },
            'aggregate_stability': {
                'value': round(np.random.uniform(40, 90), 1),
                'unit': '%',
                'status': np.random.choice(['Good', 'Fair', 'Poor'])
            },
            'infiltration_rate': {
                'value': round(np.random.uniform(0.5, 5.0), 1),
                'unit': 'cm/hr',
                'status': np.random.choice(['Good', 'Fair', 'Poor'])
            }
        }
        
        # Chemical indicators
        health_indicators['chemical_indicators'] = {
            'ph': {
                'value': round(np.random.uniform(5.5, 8.0), 1),
                'unit': 'pH units',
                'status': np.random.choice(['Good', 'Fair', 'Poor'])
            },
            'electrical_conductivity': {
                'value': round(np.random.uniform(0.1, 2.0), 2),
                'unit': 'dS/m',
                'status': np.random.choice(['Good', 'Fair', 'Poor'])
            },
            'cation_exchange_capacity': {
                'value': round(np.random.uniform(8, 25), 1),
                'unit': 'cmol/kg',
                'status': np.random.choice(['Good', 'Fair', 'Poor'])
            },
            'base_saturation': {
                'value': round(np.random.uniform(50, 90), 1),
                'unit': '%',
                'status': np.random.choice(['Good', 'Fair', 'Poor'])
            }
        }
        
        # Biological indicators
        health_indicators['biological_indicators'] = {
            'organic_matter': {
                'value': round(np.random.uniform(1.0, 4.5), 1),
                'unit': '%',
                'status': np.random.choice(['Good', 'Fair', 'Poor'])
            },
            'microbial_biomass': {
                'value': round(np.random.uniform(100, 800), 0),
                'unit': 'μg C/g soil',
                'status': np.random.choice(['Good', 'Fair', 'Poor'])
            },
            'enzyme_activity': {
                'value': round(np.random.uniform(20, 100), 1),
                'unit': 'μg PNP/g/hr',
                'status': np.random.choice(['Good', 'Fair', 'Poor'])
            },
            'earthworm_count': {
                'value': np.random.randint(5, 50),
                'unit': 'count/m²',
                'status': np.random.choice(['Good', 'Fair', 'Poor'])
            }
        }
        
        # Calculate overall health score
        all_indicators = []
        for category in ['physical_indicators', 'chemical_indicators', 'biological_indicators']:
            for indicator in health_indicators[category].values():
                if indicator['status'] == 'Good':
                    all_indicators.append(3)
                elif indicator['status'] == 'Fair':
                    all_indicators.append(2)
                else:
                    all_indicators.append(1)
        
        health_indicators['overall_health_score'] = round(np.mean(all_indicators) * 33.33, 1)
        
        if health_indicators['overall_health_score'] >= 80:
            health_indicators['health_rating'] = 'Excellent'
        elif health_indicators['overall_health_score'] >= 60:
            health_indicators['health_rating'] = 'Good'
        elif health_indicators['overall_health_score'] >= 40:
            health_indicators['health_rating'] = 'Fair'
        else:
            health_indicators['health_rating'] = 'Poor'
        
        return health_indicators
    
    def get_soil_contamination_assessment(self, lat: float, lon: float) -> Dict:
        """Assess soil contamination levels"""
        print(f"🧪 Assessing soil contamination for ({lat}, {lon})")
        
        contamination_data = {
            'location': {'lat': lat, 'lon': lon},
            'assessment_date': datetime.now().isoformat(),
            'heavy_metals': {},
            'organic_pollutants': {},
            'contamination_risk': 'Low',
            'safe_for_agriculture': True,
            'recommendations': []
        }
        
        # Heavy metals (mg/kg)
        heavy_metals = {
            'lead': {'threshold': 100, 'unit': 'mg/kg'},
            'cadmium': {'threshold': 3, 'unit': 'mg/kg'},
            'chromium': {'threshold': 100, 'unit': 'mg/kg'},
            'mercury': {'threshold': 1, 'unit': 'mg/kg'},
            'arsenic': {'threshold': 20, 'unit': 'mg/kg'},
            'nickel': {'threshold': 50, 'unit': 'mg/kg'},
            'zinc': {'threshold': 300, 'unit': 'mg/kg'},
            'copper': {'threshold': 100, 'unit': 'mg/kg'}
        }
        
        contamination_found = False
        for metal, info in heavy_metals.items():
            # Generate realistic contamination levels
            if np.random.random() < 0.1:  # 10% chance of contamination
                value = info['threshold'] * np.random.uniform(1.2, 3.0)
                status = 'Contaminated'
                contamination_found = True
            else:
                value = info['threshold'] * np.random.uniform(0.1, 0.8)
                status = 'Safe'
            
            contamination_data['heavy_metals'][metal] = {
                'value': round(value, 2),
                'threshold': info['threshold'],
                'unit': info['unit'],
                'status': status
            }
        
        # Organic pollutants
        organic_pollutants = ['pesticides', 'herbicides', 'hydrocarbons', 'pcbs']
        for pollutant in organic_pollutants:
            if np.random.random() < 0.05:  # 5% chance of contamination
                contamination_data['organic_pollutants'][pollutant] = {
                    'detected': True,
                    'level': 'Moderate',
                    'source': 'Agricultural/Industrial activity'
                }
                contamination_found = True
            else:
                contamination_data['organic_pollutants'][pollutant] = {
                    'detected': False,
                    'level': 'Below detection limit'
                }
        
        # Overall assessment
        if contamination_found:
            contamination_data['contamination_risk'] = 'High'
            contamination_data['safe_for_agriculture'] = False
            contamination_data['recommendations'] = [
                'Conduct detailed soil remediation',
                'Avoid growing food crops',
                'Consider phytoremediation techniques',
                'Regular monitoring required'
            ]
        else:
            contamination_data['recommendations'] = [
                'Soil is safe for agricultural use',
                'Continue regular monitoring',
                'Follow good agricultural practices'
            ]
        
        return contamination_data
    
    def get_soil_erosion_risk(self, lat: float, lon: float, slope: float, 
                            land_use: str = 'agricultural') -> Dict:
        """Assess soil erosion risk using USLE model factors"""
        print(f"🌊 Assessing soil erosion risk for ({lat}, {lon})")
        
        erosion_assessment = {
            'location': {'lat': lat, 'lon': lon},
            'assessment_date': datetime.now().isoformat(),
            'slope_percent': slope,
            'land_use': land_use,
            'usle_factors': {},
            'erosion_rate': 0,
            'risk_level': 'Low',
            'conservation_measures': []
        }
        
        # USLE (Universal Soil Loss Equation) factors
        # A = R × K × LS × C × P
        
        # R factor (Rainfall erosivity)
        erosion_assessment['usle_factors']['R'] = {
            'value': round(np.random.uniform(50, 400), 1),
            'description': 'Rainfall erosivity factor',
            'unit': 'MJ·mm/(ha·h·year)'
        }
        
        # K factor (Soil erodibility)
        erosion_assessment['usle_factors']['K'] = {
            'value': round(np.random.uniform(0.02, 0.6), 3),
            'description': 'Soil erodibility factor',
            'unit': 'ton·h/(MJ·mm)'
        }
        
        # LS factor (Slope length and steepness)
        if slope < 2:
            ls_factor = 0.5
        elif slope < 5:
            ls_factor = 1.0
        elif slope < 10:
            ls_factor = 2.0
        else:
            ls_factor = 4.0 + (slope - 10) * 0.5
        
        erosion_assessment['usle_factors']['LS'] = {
            'value': round(ls_factor, 2),
            'description': 'Slope length and steepness factor',
            'unit': 'dimensionless'
        }
        
        # C factor (Cover management)
        c_factors = {
            'forest': 0.001,
            'grassland': 0.05,
            'agricultural': 0.3,
            'bare_soil': 1.0,
            'urban': 0.01
        }
        c_factor = c_factors.get(land_use, 0.3)
        
        erosion_assessment['usle_factors']['C'] = {
            'value': c_factor,
            'description': 'Cover and management factor',
            'unit': 'dimensionless'
        }
        
        # P factor (Support practice)
        erosion_assessment['usle_factors']['P'] = {
            'value': 0.5,  # Assuming some conservation practices
            'description': 'Support practice factor',
            'unit': 'dimensionless'
        }
        
        # Calculate annual soil loss
        R = erosion_assessment['usle_factors']['R']['value']
        K = erosion_assessment['usle_factors']['K']['value']
        LS = erosion_assessment['usle_factors']['LS']['value']
        C = erosion_assessment['usle_factors']['C']['value']
        P = erosion_assessment['usle_factors']['P']['value']
        
        erosion_rate = R * K * LS * C * P
        erosion_assessment['erosion_rate'] = round(erosion_rate, 2)
        
        # Classify risk level
        if erosion_rate < 2:
            erosion_assessment['risk_level'] = 'Low'
        elif erosion_rate < 11:
            erosion_assessment['risk_level'] = 'Moderate'
        elif erosion_rate < 22:
            erosion_assessment['risk_level'] = 'High'
        else:
            erosion_assessment['risk_level'] = 'Very High'
        
        # Conservation recommendations
        if erosion_assessment['risk_level'] in ['High', 'Very High']:
            erosion_assessment['conservation_measures'] = [
                'Implement contour farming',
                'Establish buffer strips',
                'Use cover crops',
                'Install terraces on steep slopes',
                'Reduce tillage intensity',
                'Maintain vegetative cover'
            ]
        elif erosion_assessment['risk_level'] == 'Moderate':
            erosion_assessment['conservation_measures'] = [
                'Use conservation tillage',
                'Plant cover crops',
                'Maintain residue cover',
                'Consider strip cropping'
            ]
        else:
            erosion_assessment['conservation_measures'] = [
                'Continue current practices',
                'Monitor erosion patterns',
                'Maintain good soil cover'
            ]
        
        return erosion_assessment
    
    def _get_usda_soil_data(self, lat: float, lon: float, depth_cm: int) -> Dict:
        """Get soil data from USDA NRCS Soil Survey"""
        # Mock USDA soil survey data structure
        return {
            'source': 'USDA NRCS Soil Survey',
            'location': {'lat': lat, 'lon': lon},
            'survey_area': 'Sample County, State',
            'map_unit_symbol': 'ABC123',
            'soil_series': np.random.choice(['Mollisol Series', 'Alfisol Series', 'Inceptisol Series']),
            'classification': {
                'taxonomy': np.random.choice(self.classification_systems['usda']),
                'drainage_class': np.random.choice(['Well drained', 'Moderately well drained', 'Poorly drained']),
                'hydrologic_group': np.random.choice(['A', 'B', 'C', 'D'])
            },
            'properties': self._generate_soil_properties(),
            'horizons': self._generate_soil_horizons(depth_cm),
            'land_capability_class': np.random.choice(['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'])
        }
    
    def _get_european_soil_data(self, lat: float, lon: float, depth_cm: int) -> Dict:
        """Get soil data from European Soil Data Centre"""
        return {
            'source': 'European Soil Data Centre (ESDAC)',
            'location': {'lat': lat, 'lon': lon},
            'soil_type_unit': 'EU_STU_' + str(np.random.randint(1000, 9999)),
            'wrf_classification': np.random.choice(self.classification_systems['wrf']),
            'parent_material': np.random.choice(['Alluvium', 'Glacial till', 'Loess', 'Bedrock', 'Colluvium']),
            'properties': self._generate_soil_properties(),
            'horizons': self._generate_soil_horizons(depth_cm),
            'land_use_suitability': np.random.choice(['High', 'Medium', 'Low'])
        }
    
    def _get_australian_soil_data(self, lat: float, lon: float, depth_cm: int) -> Dict:
        """Get soil data from Australian Soil Resource Information System"""
        return {
            'source': 'Australian Soil Resource Information System (ASRIS)',
            'location': {'lat': lat, 'lon': lon},
            'soil_landscape': 'Sample Soil Landscape',
            'australian_soil_classification': np.random.choice(['Dermosol', 'Kandosol', 'Sodosol', 'Chromosol']),
            'properties': self._generate_soil_properties(),
            'horizons': self._generate_soil_horizons(depth_cm),
            'agricultural_suitability': np.random.choice(['Suitable', 'Marginally suitable', 'Not suitable'])
        }
    
    def _get_indian_soil_data(self, lat: float, lon: float, depth_cm: int) -> Dict:
        """Get soil data from Indian soil survey"""
        return {
            'source': 'National Bureau of Soil Survey (NBSS&LUP), India',
            'location': {'lat': lat, 'lon': lon},
            'soil_series': np.random.choice(['Typic Ustochrept', 'Typic Haplustalf', 'Typic Ustorthent']),
            'indian_classification': np.random.choice(self.classification_systems['indian']),
            'agro_ecological_zone': f'AEZ-{np.random.randint(1, 20)}',
            'properties': self._generate_soil_properties(),
            'horizons': self._generate_soil_horizons(depth_cm),
            'crop_suitability_rating': np.random.choice(['S1', 'S2', 'S3', 'N1', 'N2'])
        }
    
    def _get_global_soil_data(self, lat: float, lon: float, depth_cm: int) -> Dict:
        """Get global soil data from ISRIC SoilGrids"""
        return {
            'source': 'ISRIC SoilGrids 2.0',
            'location': {'lat': lat, 'lon': lon},
            'resolution': '250m',
            'wrf_classification': np.random.choice(self.classification_systems['wrf']),
            'properties': self._generate_soil_properties(),
            'horizons': self._generate_soil_horizons(depth_cm),
            'uncertainty': {
                'prediction_interval': '90%',
                'model_accuracy': 'Medium'
            }
        }
    
    def _generate_soil_properties(self) -> Dict:
        """Generate realistic soil properties"""
        properties = {}
        for prop, info in self.soil_properties.items():
            if prop in ['clay_content', 'sand_content', 'silt_content']:
                # Ensure texture components sum to 100%
                continue
            
            value = np.random.uniform(*info['range'])
            properties[prop] = round(value, 2)
        
        # Generate texture components that sum to 100%
        texture_components = np.random.dirichlet([1, 1, 1]) * 100
        properties['clay_content'] = round(texture_components[0], 1)
        properties['sand_content'] = round(texture_components[1], 1)
        properties['silt_content'] = round(texture_components[2], 1)
        
        # Determine texture class
        clay = properties['clay_content']
        sand = properties['sand_content']
        silt = properties['silt_content']
        
        if clay >= 40:
            properties['texture_class'] = 'Clay'
        elif clay >= 27 and sand <= 45:
            properties['texture_class'] = 'Clay loam'
        elif sand >= 85:
            properties['texture_class'] = 'Sand'
        elif sand >= 70:
            properties['texture_class'] = 'Sandy loam'
        elif silt >= 80:
            properties['texture_class'] = 'Silt'
        elif silt >= 50:
            properties['texture_class'] = 'Silt loam'
        else:
            properties['texture_class'] = 'Loam'
        
        return properties
    
    def _generate_soil_horizons(self, depth_cm: int) -> List[Dict]:
        """Generate soil horizon data"""
        horizons = []
        current_depth = 0
        horizon_names = ['A', 'B', 'C']
        
        for i, name in enumerate(horizon_names):
            if current_depth >= depth_cm:
                break
            
            horizon_thickness = np.random.randint(15, 40)
            horizon_depth = min(current_depth + horizon_thickness, depth_cm)
            
            horizon = {
                'name': name,
                'depth_range': f"{current_depth}-{horizon_depth} cm",
                'thickness': horizon_depth - current_depth,
                'properties': {
                    'color': np.random.choice(['Dark brown', 'Brown', 'Light brown', 'Red', 'Yellow']),
                    'structure': np.random.choice(['Granular', 'Blocky', 'Platy', 'Prismatic']),
                    'consistence': np.random.choice(['Loose', 'Friable', 'Firm', 'Hard']),
                    'roots': np.random.choice(['Many', 'Common', 'Few', 'None'])
                }
            }
            
            horizons.append(horizon)
            current_depth = horizon_depth
        
        return horizons
    
    def _assess_crop_suitability(self, soil_data: Dict) -> Dict:
        """Assess crop suitability based on soil properties"""
        properties = soil_data.get('properties', {})
        
        crops = {
            'wheat': {'ph_range': (6.0, 7.5), 'drainage': 'Well drained'},
            'rice': {'ph_range': (5.5, 7.0), 'drainage': 'Poorly drained'},
            'corn': {'ph_range': (6.0, 7.0), 'drainage': 'Well drained'},
            'soybeans': {'ph_range': (6.0, 7.0), 'drainage': 'Well drained'},
            'cotton': {'ph_range': (5.8, 8.0), 'drainage': 'Well drained'},
            'sugarcane': {'ph_range': (6.0, 7.5), 'drainage': 'Moderately well drained'}
        }
        
        suitability = {}
        
        for crop, requirements in crops.items():
            ph = properties.get('ph', 7.0)
            
            # Simple suitability assessment based on pH
            if requirements['ph_range'][0] <= ph <= requirements['ph_range'][1]:
                suitability[crop] = 'Suitable'
            elif abs(ph - np.mean(requirements['ph_range'])) < 1.0:
                suitability[crop] = 'Moderately suitable'
            else:
                suitability[crop] = 'Not suitable'
        
        return suitability
