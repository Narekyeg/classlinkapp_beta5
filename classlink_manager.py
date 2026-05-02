#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ClassLink Database Management Utility
Manage ClassLink data from command line with JSON storage
"""

import json
import os
from datetime import datetime
from pathlib import Path

class ClassLinkDatabase:
    def __init__(self, db_file='classlink_data.json'):
        """Initialize database"""
        self.db_file = db_file
        self.data = self.load_database()
    
    def load_database(self):
        """Load database from JSON file"""
        if os.path.exists(self.db_file):
            try:
                with open(self.db_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"❌ Error loading database: {e}")
                return {'students': [], 'teachers': [], 'attendance': []}
        else:
            return {'students': [], 'teachers': [], 'attendance': []}
    
    def save_database(self):
        """Save database to JSON file"""
        try:
            with open(self.db_file, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, ensure_ascii=False, indent=2)
            print(f"✓ Database saved: {self.db_file}")
            return True
        except Exception as e:
            print(f"❌ Error saving database: {e}")
            return False
    
    def add_student(self, name, email, password, grade, classroom):
        """Add a new student"""
        # Check if email exists
        if any(s['email'] == email for s in self.data['students']):
            print(f"❌ Student with email {email} already exists")
            return False
        
        student = {
            'name': name,
            'email': email,
            'password': password,
            'grade': grade,
            'classRoom': classroom,
            'createdAt': datetime.now().isoformat()
        }
        
        self.data['students'].append(student)
        self.save_database()
        print(f"✓ Student added: {name} ({email})")
        return True
    
    def add_teacher(self, name, email, password, subject, approved=False):
        """Add a new teacher"""
        # Check if email exists
        if any(t['email'] == email for t in self.data['teachers']):
            print(f"❌ Teacher with email {email} already exists")
            return False
        
        teacher = {
            'name': name,
            'email': email,
            'password': password,
            'subject': subject,
            'approved': approved,
            'createdAt': datetime.now().isoformat()
        }
        
        self.data['teachers'].append(teacher)
        self.save_database()
        print(f"✓ Teacher added: {name} ({email}) - Teaching: {subject}")
        return True
    
    def approve_teacher(self, email):
        """Approve a pending teacher"""
        for teacher in self.data['teachers']:
            if teacher['email'] == email:
                teacher['approved'] = True
                self.save_database()
                print(f"✓ Teacher approved: {teacher['name']} ({email})")
                return True
        
        print(f"❌ Teacher not found: {email}")
        return False
    
    def list_students(self):
        """List all students"""
        if not self.data['students']:
            print("No students found")
            return
        
        print("\n👥 Students:")
        print("=" * 80)
        print(f"{'Name':<20} {'Email':<30} {'Grade':<10} {'Classroom':<10}")
        print("-" * 80)
        
        for student in self.data['students']:
            print(f"{student['name']:<20} {student['email']:<30} {student['grade']:<10} {student['classRoom']:<10}")
        
        print("=" * 80)
        print(f"Total: {len(self.data['students'])} students")
    
    def list_teachers(self):
        """List all teachers"""
        if not self.data['teachers']:
            print("No teachers found")
            return
        
        print("\n👨‍🏫 Teachers:")
        print("=" * 100)
        print(f"{'Name':<20} {'Email':<30} {'Subject':<20} {'Status':<15}")
        print("-" * 100)
        
        for teacher in self.data['teachers']:
            status = "✓ Approved" if teacher['approved'] else "⏳ Pending"
            print(f"{teacher['name']:<20} {teacher['email']:<30} {teacher['subject']:<20} {status:<15}")
        
        print("=" * 100)
        print(f"Total: {len(self.data['teachers'])} teachers ({sum(1 for t in self.data['teachers'] if t['approved'])} approved)")
    
    def list_attendance(self, student_email=None):
        """List attendance records"""
        if not self.data['attendance']:
            print("No attendance records found")
            return
        
        records = self.data['attendance']
        
        if student_email:
            records = [r for r in records if r['student'] == student_email]
            if not records:
                print(f"No records found for {student_email}")
                return
        
        print("\n📋 Attendance Records:")
        print("=" * 100)
        print(f"{'Student':<30} {'Date':<15} {'Time':<15} {'Status':<15} {'Grade':<10}")
        print("-" * 100)
        
        for record in records:
            status = "✓ Present" if record['status'] == 'PRESENT' else "✗ Absent"
            print(f"{record['student']:<30} {record['date']:<15} {record['time']:<15} {status:<15} {record['grade']:<10}")
        
        print("=" * 100)
        print(f"Total: {len(records)} records")
    
    def delete_student(self, email):
        """Delete a student by email"""
        initial_count = len(self.data['students'])
        self.data['students'] = [s for s in self.data['students'] if s['email'] != email]
        
        if len(self.data['students']) < initial_count:
            self.save_database()
            print(f"✓ Student deleted: {email}")
            return True
        else:
            print(f"❌ Student not found: {email}")
            return False
    
    def delete_teacher(self, email):
        """Delete a teacher by email"""
        initial_count = len(self.data['teachers'])
        self.data['teachers'] = [t for t in self.data['teachers'] if t['email'] != email]
        
        if len(self.data['teachers']) < initial_count:
            self.save_database()
            print(f"✓ Teacher deleted: {email}")
            return True
        else:
            print(f"❌ Teacher not found: {email}")
            return False
    
    def get_statistics(self):
        """Get database statistics"""
        stats = {
            'total_students': len(self.data['students']),
            'total_teachers': len(self.data['teachers']),
            'approved_teachers': sum(1 for t in self.data['teachers'] if t['approved']),
            'pending_teachers': sum(1 for t in self.data['teachers'] if not t['approved']),
            'total_attendance': len(self.data['attendance']),
            'present_count': sum(1 for a in self.data['attendance'] if a['status'] == 'PRESENT'),
            'absent_count': sum(1 for a in self.data['attendance'] if a['status'] == 'ABSENT'),
        }
        
        if stats['total_attendance'] > 0:
            stats['attendance_rate'] = round(stats['present_count'] / stats['total_attendance'] * 100, 2)
        else:
            stats['attendance_rate'] = 0
        
        return stats
    
    def print_statistics(self):
        """Print database statistics"""
        stats = self.get_statistics()
        print("\n📊 ClassLink Database Statistics:")
        print("=" * 60)
        print(f"Total Students: {stats['total_students']}")
        print(f"Total Teachers: {stats['total_teachers']}")
        print(f"  - Approved: {stats['approved_teachers']}")
        print(f"  - Pending: {stats['pending_teachers']}")
        print(f"Total Attendance Records: {stats['total_attendance']}")
        print(f"  - Present: {stats['present_count']}")
        print(f"  - Absent: {stats['absent_count']}")
        print(f"Overall Attendance Rate: {stats['attendance_rate']}%")
        print("=" * 60)
    
    def clear_database(self):
        """Clear all database"""
        response = input("⚠️  This will delete ALL data. Are you sure? (yes/no): ")
        if response.lower() == 'yes':
            response = input("Type 'DELETE' to confirm: ")
            if response == 'DELETE':
                self.data = {'students': [], 'teachers': [], 'attendance': []}
                self.save_database()
                print("✓ Database cleared")
                return True
        
        print("❌ Cancelled")
        return False


def interactive_menu():
    """Interactive menu"""
    db = ClassLinkDatabase()
    
    while True:
        print("\n🎓 ClassLink Database Manager")
        print("=" * 60)
        print("1. View Statistics")
        print("2. List Students")
        print("3. Add Student")
        print("4. Delete Student")
        print("5. List Teachers")
        print("6. Add Teacher")
        print("7. Approve Teacher")
        print("8. Delete Teacher")
        print("9. List Attendance")
        print("10. Clear Database")
        print("0. Exit")
        print("=" * 60)
        
        choice = input("Select option (0-10): ").strip()
        
        if choice == '0':
            print("Goodbye!")
            break
        elif choice == '1':
            db.print_statistics()
        elif choice == '2':
            db.list_students()
        elif choice == '3':
            name = input("Name: ")
            email = input("Email: ")
            password = input("Password: ")
            grade = input("Grade (10/11/12): ")
            classroom = input("Classroom (e.g., 10-A): ")
            db.add_student(name, email, password, grade, classroom)
        elif choice == '4':
            email = input("Student Email: ")
            db.delete_student(email)
        elif choice == '5':
            db.list_teachers()
        elif choice == '6':
            name = input("Name: ")
            email = input("Email: ")
            password = input("Password: ")
            subject = input("Subject: ")
            db.add_teacher(name, email, password, subject)
        elif choice == '7':
            email = input("Teacher Email: ")
            db.approve_teacher(email)
        elif choice == '8':
            email = input("Teacher Email: ")
            db.delete_teacher(email)
        elif choice == '9':
            db.list_attendance()
        elif choice == '10':
            db.clear_database()
        else:
            print("❌ Invalid option")


if __name__ == '__main__':
    interactive_menu()
