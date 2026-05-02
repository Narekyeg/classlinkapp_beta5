#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ClassLink Data Analysis Script
Analyzes attendance data and creates visualizations with pandas and matplotlib
"""

import json
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from pathlib import Path
import os

class ClassLinkAnalyzer:
    def __init__(self, data_file='classlink_data.json'):
        """Initialize the analyzer"""
        self.data_file = data_file
        self.data = self.load_data()
        self.output_dir = Path('classlink_analysis')
        self.output_dir.mkdir(exist_ok=True)
        
        # Set matplotlib to use a better font for non-English text
        plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial Unicode MS', 'SimHei']
    
    def load_data(self):
        """Load data from JSON file"""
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
    
    def create_dataframes(self):
        """Create pandas DataFrames from the data"""
        students_df = pd.DataFrame(self.data.get('students', []))
        teachers_df = pd.DataFrame(self.data.get('teachers', []))
        attendance_df = pd.DataFrame(self.data.get('attendance', []))
        
        return students_df, teachers_df, attendance_df
    
    def analyze_attendance_by_grade(self):
        """Analyze attendance statistics by grade"""
        _, _, attendance_df = self.create_dataframes()
        
        if attendance_df.empty:
            print("⚠️  No attendance data to analyze")
            return None
        
        # Count attendance by grade and status
        grade_status = attendance_df.groupby(['grade', 'status']).size().unstack(fill_value=0)
        
        print("\n📊 Attendance by Grade:")
        print(grade_status)
        
        return grade_status
    
    def analyze_attendance_by_student(self):
        """Analyze attendance statistics by student"""
        _, _, attendance_df = self.create_dataframes()
        
        if attendance_df.empty:
            print("⚠️  No attendance data to analyze")
            return None
        
        # Count attendance by student
        student_attendance = attendance_df.groupby('student').agg({
            'status': lambda x: (x == 'PRESENT').sum(),
            'date': 'count'
        }).rename(columns={'status': 'Present', 'date': 'Total'})
        
        student_attendance['Absent'] = student_attendance['Total'] - student_attendance['Present']
        student_attendance['Attendance %'] = (student_attendance['Present'] / student_attendance['Total'] * 100).round(2)
        
        print("\n👥 Student Attendance Summary:")
        print(student_attendance)
        
        return student_attendance
    
    def create_attendance_pie_chart(self):
        """Create a pie chart of overall attendance"""
        _, _, attendance_df = self.create_dataframes()
        
        if attendance_df.empty:
            print("⚠️  No attendance data for pie chart")
            return None
        
        status_counts = attendance_df['status'].value_counts()
        
        fig, ax = plt.subplots(figsize=(10, 6))
        colors = ['#28a745', '#dc3545']
        labels = ['Present', 'Absent']
        
        # Map PRESENT/ABSENT to labels
        mapped_counts = []
        for label in labels:
            status_value = 'PRESENT' if label == 'Present' else 'ABSENT'
            mapped_counts.append(status_counts.get(status_value, 0))
        
        ax.pie(mapped_counts, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
        ax.set_title('Overall Attendance Status', fontsize=14, fontweight='bold')
        
        filepath = self.output_dir / 'attendance_pie_chart.png'
        plt.savefig(filepath, dpi=300, bbox_inches='tight', encoding='utf-8')
        print(f"✓ Pie chart saved: {filepath}")
        plt.close()
        
        return str(filepath)
    
    def create_attendance_by_grade_chart(self):
        """Create a bar chart of attendance by grade"""
        _, _, attendance_df = self.create_dataframes()
        
        if attendance_df.empty:
            print("⚠️  No attendance data for bar chart")
            return None
        
        grade_status = attendance_df.groupby(['grade', 'status']).size().unstack(fill_value=0)
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        grade_status.plot(kind='bar', ax=ax, color=['#28a745', '#dc3545'])
        ax.set_title('Attendance by Grade', fontsize=14, fontweight='bold')
        ax.set_xlabel('Grade', fontsize=12)
        ax.set_ylabel('Count', fontsize=12)
        ax.legend(['Present', 'Absent'], loc='upper right')
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        filepath = self.output_dir / 'attendance_by_grade.png'
        plt.savefig(filepath, dpi=300, bbox_inches='tight', encoding='utf-8')
        print(f"✓ Bar chart saved: {filepath}")
        plt.close()
        
        return str(filepath)
    
    def create_student_attendance_chart(self):
        """Create a chart showing student attendance percentages"""
        _, _, attendance_df = self.create_dataframes()
        
        if attendance_df.empty:
            print("⚠️  No attendance data for student chart")
            return None
        
        # Calculate attendance percentage per student
        student_stats = []
        for student in attendance_df['student'].unique():
            student_data = attendance_df[attendance_df['student'] == student]
            present_count = (student_data['status'] == 'PRESENT').sum()
            total_count = len(student_data)
            percentage = (present_count / total_count * 100) if total_count > 0 else 0
            student_stats.append({'student': student, 'percentage': percentage})
        
        student_df = pd.DataFrame(student_stats)
        student_df = student_df.sort_values('percentage', ascending=True)
        
        fig, ax = plt.subplots(figsize=(12, max(6, len(student_df) * 0.3)))
        
        colors = ['#28a745' if x >= 80 else '#ffc107' if x >= 60 else '#dc3545' for x in student_df['percentage']]
        ax.barh(student_df['student'], student_df['percentage'], color=colors)
        
        ax.set_title('Student Attendance Percentage', fontsize=14, fontweight='bold')
        ax.set_xlabel('Attendance %', fontsize=12)
        ax.set_xlim([0, 100])
        
        # Add percentage labels on bars
        for i, (student, percentage) in enumerate(zip(student_df['student'], student_df['percentage'])):
            ax.text(percentage + 1, i, f'{percentage:.1f}%', va='center')
        
        plt.tight_layout()
        
        filepath = self.output_dir / 'student_attendance_chart.png'
        plt.savefig(filepath, dpi=300, bbox_inches='tight', encoding='utf-8')
        print(f"✓ Student attendance chart saved: {filepath}")
        plt.close()
        
        return str(filepath)
    
    def export_analysis_to_csv(self):
        """Export analysis results to CSV"""
        _, _, attendance_df = self.create_dataframes()
        
        if attendance_df.empty:
            print("⚠️  No attendance data to export")
            return None
        
        # Analyze by student
        student_attendance = []
        for student in attendance_df['student'].unique():
            student_data = attendance_df[attendance_df['student'] == student]
            present = (student_data['status'] == 'PRESENT').sum()
            total = len(student_data)
            absent = total - present
            percentage = (present / total * 100) if total > 0 else 0
            
            student_attendance.append({
                'Student': student,
                'Total Records': total,
                'Present': present,
                'Absent': absent,
                'Attendance %': round(percentage, 2)
            })
        
        analysis_df = pd.DataFrame(student_attendance)
        
        filepath = self.output_dir / f'analysis_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
        
        try:
            analysis_df.to_csv(filepath, index=False, encoding='utf-8')
            print(f"✓ Analysis report exported: {filepath}")
            return str(filepath)
        except Exception as e:
            print(f"❌ Error exporting analysis: {e}")
            return None
    
    def get_summary_statistics(self):
        """Get summary statistics"""
        students_df, teachers_df, attendance_df = self.create_dataframes()
        
        summary = {
            'total_students': len(students_df),
            'total_teachers': len(teachers_df),
            'total_attendance_records': len(attendance_df),
            'present_count': (attendance_df['status'] == 'PRESENT').sum() if not attendance_df.empty else 0,
            'absent_count': (attendance_df['status'] == 'ABSENT').sum() if not attendance_df.empty else 0,
        }
        
        if summary['total_attendance_records'] > 0:
            summary['overall_attendance_rate'] = round(
                summary['present_count'] / summary['total_attendance_records'] * 100, 2
            )
        else:
            summary['overall_attendance_rate'] = 0
        
        return summary
    
    def print_summary(self):
        """Print summary statistics"""
        summary = self.get_summary_statistics()
        print("\n📈 ClassLink Analysis Summary:")
        print("=" * 60)
        print(f"Total Students: {summary['total_students']}")
        print(f"Total Teachers: {summary['total_teachers']}")
        print(f"Total Attendance Records: {summary['total_attendance_records']}")
        print(f"Present Count: {summary['present_count']}")
        print(f"Absent Count: {summary['absent_count']}")
        print(f"Overall Attendance Rate: {summary['overall_attendance_rate']}%")
        print("=" * 60)
    
    def run_full_analysis(self):
        """Run complete analysis and generate all visualizations"""
        print("\n🎓 ClassLink Data Analysis")
        print("=" * 60)
        
        # Print summary
        self.print_summary()
        
        # Print statistics
        print("\n📊 Analyzing attendance by grade...")
        self.analyze_attendance_by_grade()
        
        print("\n👥 Analyzing attendance by student...")
        self.analyze_attendance_by_student()
        
        # Create visualizations
        print("\n📊 Creating visualizations...")
        self.create_attendance_pie_chart()
        self.create_attendance_by_grade_chart()
        self.create_student_attendance_chart()
        
        # Export analysis
        print("\n📄 Exporting analysis to CSV...")
        self.export_analysis_to_csv()
        
        print("\n✓ Analysis completed successfully!")
        print(f"Results saved to: {self.output_dir}")


def main():
    """Main function"""
    analyzer = ClassLinkAnalyzer()
    analyzer.run_full_analysis()


if __name__ == '__main__':
    main()
