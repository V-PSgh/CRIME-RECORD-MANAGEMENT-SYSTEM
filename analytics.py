# Crime Record Management System - Analytics Module
# ML-based crime prediction and analytics using Pandas and Scikit-learn

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier, GradientBoostingRegressor
from sklearn.cluster import KMeans
from sklearn.model_selection import train_test_split
from datetime import datetime, timedelta
import mysql.connector
from mysql.connector import Error
import pickle
import os
import warnings

warnings.filterwarnings('ignore')

class CrimeAnalytics:
    """Crime Analytics and Prediction Engine"""
    
    def __init__(self, db_config):
        """Initialize analytics engine with database configuration"""
        self.db_config = db_config
        self.models = {}
        self.scalers = {}
        self.load_models()
    
    def get_db_connection(self):
        """Create database connection"""
        try:
            conn = mysql.connector.connect(**self.db_config)
            return conn
        except Error as err:
            print(f"Database error: {err}")
            return None
    
    def load_crime_data(self, days_back=365):
        """Load crime data from database"""
        conn = self.get_db_connection()
        if not conn:
            return None
        
        try:
            query = """
                SELECT 
                    f.fir_id,
                    f.fir_date,
                    ct.crime_type_id,
                    ct.crime_name,
                    ct.severity_level,
                    cl.location_id,
                    cl.location_name,
                    cl.district,
                    CLOcation HOUR(f.fir_date) as crime_hour,
                    DAYOFWEEK(f.fir_date) as day_of_week,
                    COUNT(fs.suspect_id) as suspect_count,
                    COUNT(fv.victim_id) as victim_count
                FROM FIRs f
                JOIN CrimeTypes ct ON f.crime_type_id = ct.crime_type_id
                JOIN CrimeLocations cl ON f.location_id = cl.location_id
                LEFT JOIN FIR_Suspects fs ON f.fir_id = fs.fir_id
                LEFT JOIN FIR_Victims fv ON f.fir_id = fv.fir_id
                WHERE f.fir_date >= DATE_SUB(CURDATE(), INTERVAL %s DAY)
                GROUP BY f.fir_id, f.fir_date, ct.crime_type_id, ct.crime_name,
                         ct.severity_level, cl.location_id, cl.location_name, cl.district
                ORDER BY f.fir_date DESC
            """
            
            df = pd.read_sql(query, conn, params=[days_back])
            return df
            
        except Error as err:
            print(f"Error loading data: {err}")
            return None
        finally:
            conn.close()
    
    def analyze_crime_distribution(self):
        """Analyze crime distribution by type and location"""
        df = self.load_crime_data()
        
        if df is None or df.empty:
            return None
        
        analysis = {
            'by_crime_type': df.groupby('crime_name').size().to_dict(),
            'by_location': df.groupby('location_name').size().to_dict(),
            'by_severity': df.groupby('severity_level').size().to_dict(),
            'by_hour': df.groupby('crime_hour').size().to_dict() if 'crime_hour' in df.columns else {},
            'by_day_of_week': df.groupby('day_of_week').size().to_dict() if 'day_of_week' in df.columns else {}
        }
        
        return analysis
    
    def predict_crime_hotspots(self, num_clusters=5):
        """Predict crime hotspots using K-means clustering"""
        conn = self.get_db_connection()
        if not conn:
            return None
        
        try:
            query = """
                SELECT 
                    cl.location_id,
                    cl.location_name,
                    cl.latitude,
                    cl.longitude,
                    COUNT(f.fir_id) as crime_count,
                    AVG(ct.severity_level) as avg_severity
                FROM CrimeLocations cl
                LEFT JOIN FIRs f ON cl.location_id = f.location_id
                LEFT JOIN CrimeTypes ct ON f.crime_type_id = ct.crime_type_id
                GROUP BY cl.location_id, cl.location_name, cl.latitude, cl.longitude
                HAVING crime_count > 0
            """
            
            df = pd.read_sql(query, conn)
            
            if df.empty:
                return None
            
            # Prepare features for clustering
            X = df[['latitude', 'longitude', 'crime_count']].fillna(0)
            
            # Perform K-means clustering
            kmeans = KMeans(n_clusters=min(num_clusters, len(df)), random_state=42)
            df['cluster'] = kmeans.fit_predict(X)
            
            # Identify high-risk clusters
            high_risk = df.groupby('cluster')['crime_count'].sum().nlargest(3).index.tolist()
            
            hotspots = {
                'high_risk_locations': df[df['cluster'].isin(high_risk)]['location_name'].tolist(),
                'cluster_analysis': df.groupby('cluster').agg({
                    'location_name': lambda x: list(x),
                    'crime_count': 'sum',
                    'avg_severity': 'mean'
                }).to_dict('index')
            }
            
            return hotspots
            
        except Error as err:
            print(f"Error in hotspot prediction: {err}")
            return None
        finally:
            conn.close()
    
    def predict_crime_trend(self, days_ahead=30):
        """Predict crime trends for future days"""
        df = self.load_crime_data(days_back=90)
        
        if df is None or df.empty:
            return None
        
        # Aggregate daily crime counts
        df['date'] = pd.to_datetime(df['fir_date']).dt.date
        daily_crimes = df.groupby('date').size().reset_index(name='count')
        
        # Prepare features
        daily_crimes['day_num'] = range(len(daily_crimes))
        X = daily_crimes[['day_num']].values
        y = daily_crimes['count'].values
        
        # Train prediction model
        model = GradientBoostingRegressor(n_estimators=100, random_state=42)
        model.fit(X, y)
        
        # Predict future
        future_days = np.array(range(len(daily_crimes), len(daily_crimes) + days_ahead)).reshape(-1, 1)
        predictions = model.predict(future_days)
        
        return {
            'predicted_crimes': predictions.tolist(),
            'trend': 'increasing' if predictions[-1] > predictions[0] else 'decreasing',
            'average_predicted': float(np.mean(predictions)),
            'peak_predicted_day': int(np.argmax(predictions))
        }
    
    def identify_suspect_patterns(self):
        """Identify patterns among suspects"""
        conn = self.get_db_connection()
        if not conn:
            return None
        
        try:
            query = """
                SELECT 
                    s.suspect_id,
                    s.first_name,
                    s.last_name,
                    s.risk_level,
                    COUNT(fs.fir_id) as total_cases,
                    COUNT(DISTINCT fs.fir_id) as unique_cases
                FROM Suspects s
                LEFT JOIN FIR_Suspects fs ON s.suspect_id = fs.suspect_id
                GROUP BY s.suspect_id, s.first_name, s.last_name, s.risk_level
                ORDER BY total_cases DESC
                LIMIT 20
            """
            
            df = pd.read_sql(query, conn)
            
            patterns = {
                'serial_offenders': df[df['unique_cases'] > 3][['first_name', 'last_name', 'unique_cases', 'risk_level']].to_dict('records'),
                'top_suspect': df.iloc[0].to_dict() if len(df) > 0 else None,
                'risk_distribution': df['risk_level'].value_counts().to_dict()
            }
            
            return patterns
            
        except Error as err:
            print(f"Error in suspect pattern analysis: {err}")
            return None
        finally:
            conn.close()
    
    def predict_crime_risk_score(self, location_id, days_ahead=7):
        """Predict crime risk score for a specific location"""
        conn = self.get_db_connection()
        if not conn:
            return None
        
        try:
            # Get historical data for location
            query = """
                SELECT 
                    f.fir_date,
                    ct.severity_level,
                    ct.crime_type_id
                FROM FIRs f
                JOIN CrimeTypes ct ON f.crime_type_id = ct.crime_type_id
                WHERE f.location_id = %s
                AND f.fir_date >= DATE_SUB(CURDATE(), INTERVAL 180 DAY)
                ORDER BY f.fir_date DESC
            """
            
            cursor = conn.cursor()
            cursor.execute(query, (location_id,))
            
            results = cursor.fetchall()
            
            if not results:
                return {'risk_score': 0, 'risk_level': 'Low', 'prediction': 'No recent crime data'}
            
            # Calculate risk metrics
            severity_map = {'Low': 1, 'Medium': 2, 'High': 3, 'Critical': 4}
            
            recent_count = len([r for r in results if (datetime.now() - r[0]).days <= 30])
            avg_severity = np.mean([severity_map.get(r[1], 1) for r in results])
            
            # Risk score calculation
            risk_score = min(100, (recent_count * 5) + (avg_severity * 15))
            
            risk_level = 'Low' if risk_score < 30 else 'Medium' if risk_score < 60 else 'High' if risk_score < 85 else 'Critical'
            
            return {
                'risk_score': risk_score,
                'risk_level': risk_level,
                'recent_crimes': recent_count,
                'average_severity': float(avg_severity)
            }
            
        except Error as err:
            print(f"Error in risk prediction: {err}")
            return None
        finally:
            cursor.close()
            conn.close()
    
    def generate_analytics_report(self):
        """Generate comprehensive analytics report"""
        report = {
            'timestamp': datetime.now().isoformat(),
            'crime_distribution': self.analyze_crime_distribution(),
            'hotspots': self.predict_crime_hotspots(),
            'trends': self.predict_crime_trend(),
            'suspect_patterns': self.identify_suspect_patterns()
        }
        
        return report
    
    def load_models(self):
        """Load pre-trained models if available"""
        # Placeholder for loading saved models
        pass
    
    def save_models(self):
        """Save trained models"""
        # Placeholder for saving models
        pass


# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'CRMS'
}

if __name__ == '__main__':
    # Example usage
    analytics = CrimeAnalytics(DB_CONFIG)
    
    # Generate report
    report = analytics.generate_analytics_report()
    print("Analytics Report Generated:")
    print(report)
