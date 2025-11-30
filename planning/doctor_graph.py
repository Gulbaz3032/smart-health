"""
Doctor/Hospital Graph Network
Uses NetworkX for shortest path algorithms to find doctors and hospitals
"""

import networkx as nx
from typing import List, Dict, Tuple

class DoctorGraph:
    """Manages network of doctors and hospitals"""
    
    def __init__(self):
        """Initialize doctor graph"""
        self.graph = nx.Graph()
        self.doctors = {}
        self.hospitals = {}
        self._build_graph()
    
    def _build_graph(self):
        """Build the doctor-hospital network graph"""
        # Define hospitals
        hospitals = [
            {'name': 'City General Hospital', 'location': 'Downtown', 'specialties': ['General', 'Emergency']},
            {'name': 'Medical Center', 'location': 'Uptown', 'specialties': ['Cardiology', 'Pulmonology']},
            {'name': 'Community Health Clinic', 'location': 'Suburbs', 'specialties': ['General', 'Pediatrics']},
            {'name': 'Specialty Hospital', 'location': 'Medical District', 'specialties': ['Neurology', 'Orthopedics']},
            {'name': 'Regional Medical Center', 'location': 'East Side', 'specialties': ['General', 'Oncology']}
        ]
        
        # Define doctors
        doctors = [
            {'name': 'Dr. Sarah Johnson', 'specialty': 'General Medicine', 'hospital': 'City General Hospital', 'experience': 10},
            {'name': 'Dr. Michael Chen', 'specialty': 'Cardiology', 'hospital': 'Medical Center', 'experience': 15},
            {'name': 'Dr. Emily Rodriguez', 'specialty': 'Pulmonology', 'hospital': 'Medical Center', 'experience': 8},
            {'name': 'Dr. James Wilson', 'specialty': 'General Medicine', 'hospital': 'Community Health Clinic', 'experience': 12},
            {'name': 'Dr. Lisa Anderson', 'specialty': 'Pediatrics', 'hospital': 'Community Health Clinic', 'experience': 9},
            {'name': 'Dr. Robert Brown', 'specialty': 'Neurology', 'hospital': 'Specialty Hospital', 'experience': 20},
            {'name': 'Dr. Maria Garcia', 'specialty': 'Orthopedics', 'hospital': 'Specialty Hospital', 'experience': 14},
            {'name': 'Dr. David Lee', 'specialty': 'General Medicine', 'hospital': 'Regional Medical Center', 'experience': 11},
            {'name': 'Dr. Jennifer Taylor', 'specialty': 'Oncology', 'hospital': 'Regional Medical Center', 'experience': 16},
            {'name': 'Dr. Thomas Moore', 'specialty': 'Emergency Medicine', 'hospital': 'City General Hospital', 'experience': 7}
        ]
        
        # Store data
        for hospital in hospitals:
            self.hospitals[hospital['name']] = hospital
        
        for doctor in doctors:
            self.doctors[doctor['name']] = doctor
        
        # Build graph: hospitals and doctors as nodes
        for hospital in hospitals:
            self.graph.add_node(hospital['name'], type='hospital', **hospital)
        
        for doctor in doctors:
            self.graph.add_node(doctor['name'], type='doctor', **doctor)
            # Connect doctor to their hospital
            self.graph.add_edge(doctor['name'], doctor['hospital'], weight=1)
        
        # Connect hospitals (representing travel distance)
        hospital_connections = [
            ('City General Hospital', 'Medical Center', 5),
            ('City General Hospital', 'Community Health Clinic', 8),
            ('Medical Center', 'Specialty Hospital', 3),
            ('Community Health Clinic', 'Regional Medical Center', 6),
            ('Specialty Hospital', 'Regional Medical Center', 4)
        ]
        
        for h1, h2, distance in hospital_connections:
            self.graph.add_edge(h1, h2, weight=distance)
    
    def get_all_doctors(self) -> List[Dict]:
        """Get list of all doctors"""
        return list(self.doctors.values())
    
    def search_doctors(self, specialty: str = '', location: str = '') -> List[Dict]:
        """
        Search for doctors by specialty and/or location
        
        Args:
            specialty: Doctor specialty to filter
            location: Hospital location to filter
            
        Returns:
            List of matching doctors
        """
        results = []
        
        for doctor_name, doctor_data in self.doctors.items():
            match = True
            
            if specialty:
                if specialty.lower() not in doctor_data['specialty'].lower():
                    match = False
            
            if location and match:
                hospital = self.hospitals.get(doctor_data['hospital'], {})
                if location.lower() not in hospital.get('location', '').lower():
                    match = False
            
            if match:
                doctor_info = doctor_data.copy()
                doctor_info['hospital_info'] = self.hospitals.get(doctor_data['hospital'], {})
                results.append(doctor_info)
        
        return results
    
    def find_shortest_path(self, start_location: str, target_doctor: str) -> Tuple[List[str], float]:
        """
        Find shortest path to a doctor using Dijkstra's algorithm
        
        Args:
            start_location: Starting location/hospital
            target_doctor: Target doctor name
            
        Returns:
            Tuple of (path, total_distance)
        """
        try:
            if target_doctor not in self.graph:
                return [], float('inf')
            
            # Find shortest path
            path = nx.shortest_path(self.graph, start_location, target_doctor, weight='weight')
            distance = nx.shortest_path_length(self.graph, start_location, target_doctor, weight='weight')
            
            return path, distance
        except (nx.NetworkXNoPath, nx.NodeNotFound):
            return [], float('inf')
    
    def recommend_doctor(self, specialty: str, location: str = '') -> List[Dict]:
        """
        Recommend doctors based on specialty and location
        
        Args:
            specialty: Required specialty
            location: Preferred location (optional)
            
        Returns:
            List of recommended doctors with path information
        """
        matching_doctors = self.search_doctors(specialty, location)
        
        # Add path information if location is specified
        if location:
            for doctor in matching_doctors:
                hospital = doctor['hospital']
                path, distance = self.find_shortest_path(location, doctor['name'])
                doctor['path'] = path
                doctor['distance'] = distance
        
        # Sort by experience (higher is better)
        matching_doctors.sort(key=lambda x: x.get('experience', 0), reverse=True)
        
        return matching_doctors

