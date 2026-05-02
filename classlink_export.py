#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ClassLink Data Export Script
Exports student, teacher, and attendance data to CSV files with proper UTF-8 encoding
"""

import json
import csv
from datetime import datetime
import os
from pathlib import Path

class ClassLinkExporter:
    def __init__(self, data_file='classlink_data.json'):
        """Initialize the exporter with a data file"""
        self.data_file = data_file
        self.data = self.load_data()
        self.timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        self.output_dir = Path('classlink_exports')
        self.output_dir.mkdir(exist_ok=True)
    
    def load_data(self):
        """Load data from JSON file or return empty structure"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"❌ Error loading data: {e}")
                return {'students': [], 'teachers': [], 'attendance': []}
        else:
            print(f"⚠️  Data file not found: {self.data_file}")
            return {'students': [], 'teachers': [], 'attendance': []}
    
    def export_students(self, filename=None):
        """Export student data to CSV"""
        if not filename:
            filename = f'students_{self.timestamp}.csv'
        
        filepath = self.output_dir / filename
        students = self.data.get('students', [])
        
        if not students:
            print("⚠️  No student data to export")
            return None
        
        try:
            with open(filepath, 'w', newline='', encoding='utf-8') as f:
                # Add BOM for proper UTF-8 encoding in Excel
                f.write('\ufeff')
                
                fieldnames = ['Անուն', 'Էլ. փոստ', 'Դասարան', 'Դասասենյակ', 'Ստեղծման ամսաթիվ']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                
                writer.writeheader()
                for student in students:
                    writer.writerow({
                        'Անուն': student.get('name', ''),
                        'Էլ. փոստ': student.get('email', ''),
                        'Դասարան': student.get('grade', ''),
                        'Դասասենյակ': student.get('classRoom', ''),
                        'Ստեղծման ամսաթիվ': student.get('createdAt', '')
                    })
            
            print(f"✓ Students exported: {filepath}")
            return str(filepath)
        except Exception as e:
            print(f"❌ Error exporting students: {e}")
            return None
    
    def export_teachers(self, filename=None):
        """Export teacher data to CSV"""
        if not filename:
            filename = f'teachers_{self.timestamp}.csv'
        
        filepath = self.output_dir / filename
        teachers = self.data.get('teachers', [])
        
        if not teachers:
            print("⚠️  No teacher data to export")
            return None
        
        try:
            with open(filepath, 'w', newline='', encoding='utf-8') as f:
                f.write('\ufeff')  # UTF-8 BOM
                
                fieldnames = ['Անուն', 'Էլ. փոստ', 'Առարկա', 'Հաստատված', 'Ստեղծման ամսաթիվ']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                
                writer.writeheader()
                for teacher in teachers:
                    writer.writerow({
                        'Անուն': teacher.get('name', ''),
                        'Էլ. փոստ': teacher.get('email', ''),
                        'Առարկա': teacher.get('subject', ''),
                        'Հաստատված': 'Այո' if teacher.get('approved', False) else 'Ոչ',
                        'Ստեղծման ամսաթիվ': teacher.get('createdAt', '')
                    })
            
            print(f"✓ Teachers exported: {filepath}")
            return str(filepath)
        except Exception as e:
            print(f"❌ Error exporting teachers: {e}")
            return None
    
    def export_attendance(self, filename=None):
        """Export attendance data to CSV"""
        if not filename:
            filename = f'attendance_{self.timestamp}.csv'
        
        filepath = self.output_dir / filename
        attendance = self.data.get('attendance', [])
        
        if not attendance:
            print("⚠️  No attendance data to export")
            return None
        
        try:
            with open(filepath, 'w', newline='', encoding='utf-8') as f:
                f.write('\ufeff')  # UTF-8 BOM
                
                fieldnames = ['Աշակերտ', 'Էլ. փոստ', 'Ամսաթիվ', 'Ժամանակ', 'Կարգավիճակ', 'Դասարան']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                
                writer.writeheader()
                for record in attendance:
                    writer.writerow({
                        'Աշակերտ': record.get('student', ''),
                        'Էլ. փոստ': record.get('student', ''),
                        'Ամսաթիվ': record.get('date', ''),
                        'Ժամանակ': record.get('time', ''),
                        'Կարգավիճակ': 'Ներկա' if record.get('status') == 'PRESENT' else 'Բացակա',
                        'Դասարան': record.get('grade', '')
                    })
            
            print(f"✓ Attendance exported: {filepath}")
            return str(filepath)
        except Exception as e:
            print(f"❌ Error exporting attendance: {e}")
            return None
    
    def export_all(self):
        """Export all data at once"""
        print("\n📊 Exporting ClassLink Data...")
        print("=" * 50)
        
        results = {
            'students': self.export_students(),
            'teachers': self.export_teachers(),
            'attendance': self.export_attendance()
        }
        
        print("=" * 50)
        print(f"✓ All exports completed to: {self.output_dir}")
        return results
    
    def get_statistics(self):
        """Get basic statistics about the data"""
        stats = {
            'total_students': len(self.data.get('students', [])),
            'total_teachers': len(self.data.get('teachers', [])),
            'total_attendance': len(self.data.get('attendance', [])),
            'approved_teachers': sum(1 for t in self.data.get('teachers', []) if t.get('approved', False)),
            'pending_teachers': sum(1 for t in self.data.get('teachers', []) if not t.get('approved', False))
        }
        return stats
    
    def print_statistics(self):
        """Print data statistics"""
        stats = self.get_statistics()
        print("\n📈 ClassLink Statistics:")
        print("=" * 50)
        print(f"Total Students: {stats['total_students']}")
        print(f"Total Teachers: {stats['total_teachers']}")
        print(f"  - Approved: {stats['approved_teachers']}")
        print(f"  - Pending: {stats['pending_teachers']}")
        print(f"Total Attendance Records: {stats['total_attendance']}")
        print("=" * 50)


def main():
    """Main function"""
    print("🎓 ClassLink Data Export Tool")
    print("=" * 50)
    
    exporter = ClassLinkExporter()
    
    # Print statistics
    exporter.print_statistics()
    
    # Export all data
    results = exporter.export_all()
    
    print("\n✓ Export completed successfully!")


if __name__ == '__main__':
    main()
