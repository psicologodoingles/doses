export { initializeApp } from 'firebase/app';
export { getAuth, onAuthStateChanged, GoogleAuthProvider, signInWithPopup, signInWithEmailAndPassword,
  createUserWithEmailAndPassword, sendPasswordResetEmail, updateProfile, signOut, deleteUser, connectAuthEmulator } from 'firebase/auth';
export { getFirestore, doc, getDoc, getDocs, setDoc, updateDoc, deleteDoc, deleteField, collection, serverTimestamp, increment, Timestamp, connectFirestoreEmulator } from 'firebase/firestore/lite';
