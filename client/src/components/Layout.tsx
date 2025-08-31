import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';

interface LayoutProps {
  children: React.ReactNode;
}

const Layout: React.FC<LayoutProps> = ({ children }) => {
  const { user, logout } = useAuth();
  const location = useLocation();

  const navigation = [
    { name: 'Dashboard', href: '/dashboard', current: location.pathname === '/dashboard' },
    { name: 'Courses', href: '/courses', current: location.pathname.startsWith('/courses') },
    { name: 'Profile', href: '/profile', current: location.pathname === '/profile' },
  ];

  return (
    <div style={{ minHeight: '100vh' }}>
      <nav className="navbar">
        <div className="container">
          <div className="navbar-content">
            <div>
              <h1 style={{ margin: 0, fontSize: '20px' }}>
                Responsible AI Learning Platform
              </h1>
            </div>
            <div className="nav-links">
              {navigation.map((item) => (
                <Link
                  key={item.name}
                  to={item.href}
                  className={`nav-link ${item.current ? 'active' : ''}`}
                >
                  {item.name}
                </Link>
              ))}
              <span style={{ color: '#666' }}>Welcome, {user?.firstName}!</span>
              <button
                onClick={logout}
                className="btn btn-secondary"
                style={{ marginLeft: '10px' }}
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </nav>
      <main className="container" style={{ paddingTop: '20px' }}>
        {children}
      </main>
    </div>
  );
};

export default Layout;