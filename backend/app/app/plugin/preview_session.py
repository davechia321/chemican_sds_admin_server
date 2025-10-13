import uuid
import time
import logging
from typing import Dict, Any, Optional
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class PreviewSession:
    """Individual preview session data"""
    
    def __init__(self, session_id: str, request_data: Dict[str, Any]):
        self.session_id = session_id
        self.request_data = request_data
        self.results: Optional[Dict[str, Any]] = None
        self.status = "pending"  # pending, processing, completed, error
        self.message = ""
        self.created_at = datetime.now()
        self.expires_at = datetime.now() + timedelta(hours=2)  # 2 hour expiry
        self.execution_time = 0.0
    
    def is_expired(self) -> bool:
        """Check if session has expired"""
        return datetime.now() > self.expires_at
    
    def update_results(self, results: Dict[str, Any], status: str, message: str, execution_time: float = 0.0):
        """Update session with results"""
        self.results = results
        self.status = status
        self.message = message
        self.execution_time = execution_time


class PreviewSessionManager:
    """Manages temporary preview sessions"""
    
    def __init__(self):
        self._sessions: Dict[str, PreviewSession] = {}
        self._cleanup_interval = 300  # 5 minutes
        self._last_cleanup = time.time()
    
    def create_session(self, request_data: Dict[str, Any]) -> str:
        """Create a new preview session"""
        session_id = str(uuid.uuid4())
        session = PreviewSession(session_id, request_data)
        self._sessions[session_id] = session
        
        # Periodic cleanup of expired sessions
        self._cleanup_expired_sessions()
        
        logger.info(f"Created preview session: {session_id}")
        return session_id
    
    def get_session(self, session_id: str) -> Optional[PreviewSession]:
        """Get session by ID"""
        
        session = self._sessions.get(session_id)
        if session and session.is_expired():
            self.delete_session(session_id)
            return None
        return session
    
    def update_session_results(self, session_id: str, results: Dict[str, Any], status: str, message: str, execution_time: float = 0.0):
        """Update session with preview results"""
        session = self.get_session(session_id)
        if session:
            session.update_results(results, status, message, execution_time)
            logger.info(f"Updated session {session_id} with status: {status}")
    
    def delete_session(self, session_id: str):
        """Delete a session"""
        if session_id in self._sessions:
            del self._sessions[session_id]
            logger.info(f"Deleted preview session: {session_id}")
    

    def _cleanup_expired_sessions(self):
        """Clean up expired sessions"""
        current_time = time.time()
        if current_time - self._last_cleanup < self._cleanup_interval:
            return
        
        expired_sessions = [
            session_id for session_id, session in self._sessions.items()
            if session.is_expired()
        ]
        
        for session_id in expired_sessions:
            self.delete_session(session_id)
        
        if expired_sessions:
            logger.info(f"Cleaned up {len(expired_sessions)} expired preview sessions")
        
        self._last_cleanup = current_time
    
    def get_session_count(self) -> int:
        """Get current number of active sessions"""
        return len(self._sessions)


# Global instance
preview_session_manager = PreviewSessionManager()