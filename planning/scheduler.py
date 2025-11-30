"""
Appointment Scheduler
Manages appointment scheduling with conflict detection
"""

from datetime import datetime, timedelta
from typing import List, Dict, Optional
import json
import os

class AppointmentScheduler:
    """Manages appointment scheduling"""
    
    def __init__(self):
        """Initialize scheduler"""
        self.appointments_file = os.path.join(os.path.dirname(__file__), '..', 'appointments.json')
        self.appointments = self._load_appointments()
        self.working_hours = {
            'start': 9,  # 9 AM
            'end': 17,   # 5 PM
            'duration': 30  # 30 minutes per appointment
        }
    
    def _load_appointments(self) -> Dict:
        """Load appointments from file"""
        try:
            if os.path.exists(self.appointments_file):
                with open(self.appointments_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return {}
    
    def _save_appointments(self):
        """Save appointments to file"""
        try:
            with open(self.appointments_file, 'w', encoding='utf-8') as f:
                json.dump(self.appointments, f, indent=2, default=str)
        except:
            pass
    
    def _parse_datetime(self, date_str: str, time_str: str) -> Optional[datetime]:
        """Parse date and time strings into datetime object"""
        try:
            # Combine date and time
            datetime_str = f"{date_str} {time_str}"
            dt = datetime.strptime(datetime_str, "%Y-%m-%d %H:%M")
            return dt
        except:
            return None
    
    def _is_valid_time_slot(self, dt: datetime) -> bool:
        """Check if time slot is within working hours"""
        hour = dt.hour
        minute = dt.minute
        
        # Check if within working hours
        if hour < self.working_hours['start'] or hour >= self.working_hours['end']:
            return False
        
        # Check if time is on the hour or half-hour (for 30-minute slots)
        if minute not in [0, 30]:
            return False
        
        # Don't allow appointments in the past
        if dt < datetime.now():
            return False
        
        return True
    
    def _is_slot_available(self, doctor_name: str, dt: datetime) -> bool:
        """Check if time slot is available for doctor"""
        doctor_key = doctor_name
        
        if doctor_key not in self.appointments:
            return True
        
        # Check for conflicts
        appointment_time = dt
        appointment_end = appointment_time + timedelta(minutes=self.working_hours['duration'])
        
        for existing in self.appointments[doctor_key]:
            existing_time = datetime.fromisoformat(existing['datetime'])
            existing_end = existing_time + timedelta(minutes=self.working_hours['duration'])
            
            # Check for overlap
            if not (appointment_end <= existing_time or appointment_time >= existing_end):
                return False
        
        return True
    
    def get_available_slots(self, doctor_name: str, date: str) -> List[str]:
        """
        Get available time slots for a doctor on a given date
        
        Args:
            doctor_name: Name of the doctor
            date: Date in YYYY-MM-DD format
            
        Returns:
            List of available time slots (HH:MM format)
        """
        available = []
        
        try:
            date_obj = datetime.strptime(date, "%Y-%m-%d")
        except:
            return available
        
        # Generate time slots for the day
        for hour in range(self.working_hours['start'], self.working_hours['end']):
            for minute in [0, 30]:
                time_str = f"{hour:02d}:{minute:02d}"
                dt = datetime.combine(date_obj.date(), datetime.strptime(time_str, "%H:%M").time())
                
                if self._is_valid_time_slot(dt) and self._is_slot_available(doctor_name, dt):
                    available.append(time_str)
        
        return available
    
    def schedule_appointment(self, doctor_name: str, date: str, time: str) -> Optional[Dict]:
        """
        Schedule an appointment
        
        Args:
            doctor_name: Name of the doctor
            date: Date in YYYY-MM-DD format
            time: Time in HH:MM format
            
        Returns:
            Appointment dictionary if successful, None otherwise
        """
        dt = self._parse_datetime(date, time)
        if not dt:
            return None
        
        if not self._is_valid_time_slot(dt):
            return None
        
        if not self._is_slot_available(doctor_name, dt):
            return None
        
        # Create appointment
        appointment = {
            'doctor': doctor_name,
            'datetime': dt.isoformat(),
            'date': date,
            'time': time,
            'status': 'scheduled'
        }
        
        # Add to appointments
        if doctor_name not in self.appointments:
            self.appointments[doctor_name] = []
        
        self.appointments[doctor_name].append(appointment)
        self._save_appointments()
        
        return appointment
    
    def get_appointments(self, doctor_name: str = None) -> List[Dict]:
        """
        Get appointments
        
        Args:
            doctor_name: Filter by doctor name (optional)
            
        Returns:
            List of appointments
        """
        all_appointments = []
        
        if doctor_name:
            if doctor_name in self.appointments:
                all_appointments = self.appointments[doctor_name]
        else:
            for doctor_appointments in self.appointments.values():
                all_appointments.extend(doctor_appointments)
        
        # Sort by datetime
        all_appointments.sort(key=lambda x: x.get('datetime', ''))
        
        return all_appointments

