'use client';
import { createContext, useContext, useState, useEffect } from 'react';

const AuthContext = createContext({ 
    isLoggedIn: false, 
    login: () => {}, 
    logout: () => {} 
});

export const AuthProvider = ({ children }: { children: React.ReactNode }) => {
    const [isLoggedIn, setIsLoggedIn] = useState(false);

    useEffect(() => {
        setIsLoggedIn(!!localStorage.getItem('access_token'));
    }, []);

    return (
        <AuthContext.Provider value={{ isLoggedIn, login: () => setIsLoggedIn(true), logout: () => {
            localStorage.removeItem('access_token');
            setIsLoggedIn(false);
        }}}>
            {children}
        </AuthContext.Provider>
    );
};

export const useAuth = () => useContext(AuthContext);