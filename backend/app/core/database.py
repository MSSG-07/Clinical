"""
Clinical Guardian CDSS - MongoDB Cloud Connection (Motor async driver)
"""
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from app.core.config import settings
from typing import Optional
import logging

logger = logging.getLogger(__name__)


class MongoDB:
    client: Optional[AsyncIOMotorClient] = None
    db: Optional[AsyncIOMotorDatabase] = None

    async def connect(self):
        """Connect to MongoDB Cloud Atlas"""
        try:
            self.client = AsyncIOMotorClient(
                settings.MONGODB_URL,
                maxPoolSize=50,
                minPoolSize=10,
                serverSelectionTimeoutMS=5000,
            )
            self.db = self.client[settings.MONGODB_DB_NAME]
            # Verify connection
            await self.client.admin.command("ping")
            logger.info(f"✅ Connected to MongoDB: {settings.MONGODB_DB_NAME}")
            # Create indexes
            await self._create_indexes()
        except Exception as e:
            logger.error(f"❌ MongoDB connection failed: {e}")
            raise

    async def _create_indexes(self):
        """Create database indexes for performance"""
        # Patients collection
        await self.db.patients.create_index("patient_id", unique=True)
        await self.db.patients.create_index("name")
        await self.db.patients.create_index("status")

        # Vitals collection
        await self.db.vitals.create_index("patient_id")
        await self.db.vitals.create_index([("patient_id", 1), ("recorded_at", -1)])

        # Medications collection
        await self.db.medications.create_index("patient_id")
        await self.db.medications.create_index("drug_name")

        # Lab results collection
        await self.db.lab_results.create_index("patient_id")
        await self.db.lab_results.create_index([("patient_id", 1), ("test_date", -1)])

        # Alerts collection
        await self.db.alerts.create_index("patient_id")
        await self.db.alerts.create_index("severity")
        await self.db.alerts.create_index("is_acknowledged")
        await self.db.alerts.create_index([("patient_id", 1), ("created_at", -1)])

        # Recommendations collection
        await self.db.recommendations.create_index("patient_id")

        # Workflow events
        await self.db.workflow_events.create_index("patient_id")
        await self.db.workflow_events.create_index("event_type")
        await self.db.workflow_events.create_index("timestamp")

        # Clinical timeline
        await self.db.clinical_timeline.create_index([("patient_id", 1), ("timestamp", -1)])

        logger.info("📊 Database indexes created successfully")

    async def disconnect(self):
        """Disconnect from MongoDB"""
        if self.client:
            self.client.close()
            logger.info("🔌 Disconnected from MongoDB")

    def get_db(self) -> AsyncIOMotorDatabase:
        """Get database instance"""
        return self.db


mongodb = MongoDB()


async def get_database() -> AsyncIOMotorDatabase:
    """Dependency to get DB instance"""
    return mongodb.get_db()
